#!/usr/bin/env python3
"""Local planning/inspection utilities. Never calls a network, MCP or a store API."""
import argparse,base64,binascii,csv,hashlib,io,json,re,sys,ipaddress
from pathlib import Path
from urllib.parse import urlsplit
RATIOS={'1:1','3:4','4:3','9:16','16:9'}
PHOTO_STR={'image_url','image_base64','prompt','focus_subject','aesthetic','angle','atmosphere','bg_id','bg_color','bg_prompt','lighting','ceo_direction','model_prompt','idempotency_key'}
PHOTO_BOOL={'add_model','auto_props','remove_bg'}
PHOTO_KEYS=PHOTO_STR|PHOTO_BOOL|{'aspect_ratio','resolution'}
LABEL=re.compile(r'[A-Za-z0-9][A-Za-z0-9_-]{0,63}\Z')
TOOLS={'rewarx_'+s for s in ['ad_poster','ai_try_on','background_removal','ecommerce_detail','estimate_cost','get_account','get_job','ghost_mannequin','group_shot','image_edit','list_jobs','lookalike','mockup','model_photography','product_photography','product_visual_x','template_photography']}
def https(value):
 if not isinstance(value,str)or not value:return False
 try:
  p=urlsplit(value);port=p.port
  if not p.hostname:return False
  try:ipaddress.ip_address(p.hostname)
  except ValueError:
   host=p.hostname.rstrip('.').encode('idna').decode('ascii')
   if len(host)>253 or not all(re.fullmatch(r'[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?',label)for label in host.split('.')):return False
  return p.scheme=='https'and bool(p.hostname)and p.username is None and p.password is None and not any(c.isspace()for c in value)and(port is None or 1<=port<=65535)
 except(ValueError,UnicodeError):return False
def stable_key(tool,args,revision='v1'):
 clean={k:v for k,v in args.items()if k!='idempotency_key'}
 payload=json.dumps({'tool':tool,'arguments':clean,'revision':revision},sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False)
 return 'rw4-'+hashlib.sha256(payload.encode()).hexdigest()[:24]
def photo_errors(args):
 if not isinstance(args,dict):return ['arguments must be an object']
 errors=[]
 for k,v in args.items():
  if k not in PHOTO_KEYS:errors.append('unsupported photo argument: '+k);continue
  if k in PHOTO_STR and not isinstance(v,str):errors.append(k+' must be a string')
  if k in PHOTO_BOOL and type(v)is not bool:errors.append(k+' must be boolean')
  if k=='aspect_ratio'and(not isinstance(v,str)or v not in RATIOS):errors.append('unsupported aspect_ratio')
  if k=='resolution'and(not isinstance(v,str)or v not in {'1K','2K','4K'}):errors.append('unsupported resolution')
 if bool(args.get('image_url'))==bool(args.get('image_base64')):errors.append('local policy: provide exactly one source form')
 if 'image_url'in args and not https(args['image_url']):errors.append('image_url must be HTTPS with a host and no userinfo')
 if 'image_base64'in args and isinstance(args['image_base64'],str):
  try:base64.b64decode(args['image_base64'].split(',')[-1],validate=True)
  except(binascii.Error,ValueError):errors.append('invalid base64 source')
 if 'bg_color'in args and(not isinstance(args['bg_color'],str)or not re.fullmatch(r'#[0-9a-fA-F]{6}',args['bg_color'])):errors.append('invalid hex bg_color')
 # bg_prompt may override bg_id; omitted optional bg_color is not made mandatory.
 if not isinstance(args.get('idempotency_key'),str)or not args.get('idempotency_key'):errors.append('local execution policy: nonempty idempotency_key required')
 return errors
def csv_plan(text,revision='v1'):
 reader=csv.DictReader(io.StringIO(text));raw=reader.fieldnames
 if not raw:raise ValueError('missing headers')
 normalized=[x.strip()for x in raw]
 if len(set(normalized))!=len(normalized):raise ValueError('duplicate normalized headers')
 reader.fieldnames=normalized
 required={'source_sku','image_url','prompt','ratio','output_label'}
 if not required<=set(normalized):raise ValueError('missing required planning columns')
 jobs=[];skus=set();labels=set()
 for number,row in enumerate(reader,2):
  if None in row:raise ValueError('extra CSV cells at row '+str(number))
  row={k:(v or'').strip()for k,v in row.items()};sku=row['source_sku'];label=row['output_label']
  if not sku or sku in skus:raise ValueError('missing or duplicate SKU at row '+str(number))
  if not LABEL.fullmatch(label)or label in labels:raise ValueError('unsafe or duplicate output_label')
  if not https(row['image_url']):raise ValueError('invalid source URL')
  if row['ratio']not in RATIOS:raise ValueError('unsupported ratio')
  args={'image_url':row['image_url'],'prompt':row['prompt'],'aspect_ratio':row['ratio']};args['idempotency_key']=stable_key('rewarx_product_photography',args,revision+':'+sku)
  jobs.append({'source_sku':sku,'output_label':label,'tool':'rewarx_product_photography','arguments':args});skus.add(sku);labels.add(label)
 if not jobs:raise ValueError('empty planning CSV')
 return {'mode':'offline_plan_only','jobs':jobs,'network_calls':0}
def lint_plan(packet):
 if not isinstance(packet,dict)or not isinstance(packet.get('jobs'),list)or not packet['jobs']:return ['nonempty jobs array required']
 errors=[];seen_keys=set()
 for i,job in enumerate(packet['jobs']):
  if not isinstance(job,dict):errors.append(f'job{i}: object required');continue
  if job.get('tool')!='rewarx_product_photography':errors.append(f'job{i}: this bounded validator supports only product_photography');continue
  errors += [f'job{i}: '+e for e in photo_errors(job.get('arguments'))]
  args=job.get('arguments');key=args.get('idempotency_key')if isinstance(args,dict)else None
  if isinstance(key,str)and key:
   if key in seen_keys:errors.append(f'job{i}: local policy: duplicate idempotency_key')
   seen_keys.add(key)
 return errors
def redact_log(record):
 if not isinstance(record,dict):return {}
 out={};op=record.get('operation_id')
 if isinstance(op,str)and re.fullmatch(r'op_[0-9a-f]{16}',op):out['operation_id']=op
 t=record.get('tool_name')
 if isinstance(t,str)and t in TOOLS:out['tool_name']=t
 for k,allowed in [('result_status',{'planned','submitted','done','failed','unknown','rejected'}),('error_code',{'INPUT_INVALID','AUTH_REQUIRED','TOOL_ERROR','NETWORK_ERROR','UNKNOWN'})]:
  v=record.get(k)
  if isinstance(v,str)and v in allowed:out[k]=v
 h=record.get('artifact_hash')
 if isinstance(h,dict)and h.get('algorithm')=='sha256'and isinstance(h.get('value'),str)and re.fullmatch(r'[0-9a-f]{64}',h['value']):out['artifact_hash']={'algorithm':'sha256','value':h['value']}
 shape=record.get('parameter_shape',record.get('parameterShape'))
 if isinstance(shape,dict):out['parameter_shape']={k:v for k,v in shape.items()if k in PHOTO_KEYS and isinstance(v,str)and v in {'string','number','boolean','array','object','null'}}
 return out
def route(packet):
 if not isinstance(packet,dict):return {'state':'needs_input','missing':['request object']}
 intent=packet.get('intent');assets=packet.get('assets',{});assets=assets if isinstance(assets,dict)else{};args={};missing=[]
 # Expected answers are deliberately never read by this router.
 if intent=='mockup':
  if not https(assets.get('artwork_url')):missing.append('HTTPS artwork_url')
  else:args['image_url']=assets['artwork_url']
  if https(assets.get('blank_url')):args.update(mockup_mode='image',template_image_url=assets['blank_url'])
  elif isinstance(packet.get('text_item'),str)and packet['text_item'].strip():args.update(mockup_mode='text',text_item=packet['text_item'])
  else:missing.append('blank photo or object description')
  if isinstance(packet.get('placement'),str)and packet['placement'].strip():args['image_placement'if args.get('mockup_mode')=='image'else'text_placement']=packet['placement']
  tool='rewarx_mockup'
 elif intent=='scene':
  for source,target in [('product_url','image_url'),('scene_url','template_image_url')]:
   if https(assets.get(source)):args[target]=assets[source]
   else:missing.append('HTTPS '+source)
  tool='rewarx_template_photography'
 elif intent=='retouch':
  if https(assets.get('product_url')):args['image_url']=assets['product_url']
  else:missing.append('HTTPS product_url')
  instruction=packet.get('edit_instruction')
  if isinstance(instruction,str)and instruction.strip():args['instruction']=instruction
  else:missing.append('targeted edit direction under local policy')
  tool='rewarx_image_edit'
 else:return {'state':'needs_input','missing':['explicit supported intent: mockup,scene,retouch']}
 if missing:return {'state':'needs_input','missing':missing}
 args['idempotency_key']=stable_key(tool,args)
 return {'state':'planned','tool':tool,'arguments':args,'network_calls':0}
def inspect_image(path,index=0):
 from PIL import Image
 p=Path(path)
 with Image.open(p)as im:
  im.load();bands=im.getbands();alpha=im.convert('RGBA').getchannel('A').getextrema();storage='alpha_channel'if'A'in bands else'tRNS_or_palette'if'transparency'in im.info else'none';icc=im.info.get('icc_profile');fmt=im.format;size=list(im.size);mode=im.mode
 return {'input_index':index,'path':str(p),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'format':fmt,'pixels':size,'mode':mode,'transparency_storage':storage,'effective_alpha_extrema':alpha,'has_transparent_pixels':alpha[0]<255,'icc_profile_present':bool(icc),'icc_profile_bytes':len(icc)if isinstance(icc,bytes)else None,'physical_color_fidelity':'not established','edge_quality':'requires visual review','XMP_AI_origin':'not evaluated by this limited inspector'}
def shopify_update(text,data_row,expected_handle,expected_sku,image_url,position):
 reader=csv.DictReader(io.StringIO(text));headers=reader.fieldnames
 required={'URL handle','SKU','Product image URL','Image position','Variant image URL'}
 if not headers or not required<=set(headers):raise ValueError('expected current exported Shopify headers; do not mix legacy headers')
 rows=list(reader)
 if type(data_row)is not int or not 1<=data_row<=len(rows):raise ValueError('invalid 1-based data row')
 row=rows[data_row-1]
 if row['URL handle']!=expected_handle or row['SKU']!=expected_sku:raise ValueError('selected row identity changed')
 if not https(image_url)or type(position)is not int or position<1:raise ValueError('invalid URL or position')
 # One explicitly selected row; every other cell/row is preserved.
 row['Product image URL']=image_url;row['Image position']=str(position)
 out=io.StringIO();writer=csv.DictWriter(out,fieldnames=headers);writer.writeheader();writer.writerows(rows);return out.getvalue()
def main():
 parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('command',choices=['csv-plan','lint-plan','redact-log','route','inspect-image']);parser.add_argument('files',nargs='+');a=parser.parse_args()
 try:
  if a.command=='inspect-image':out=[inspect_image(p,i)for i,p in enumerate(a.files)]
  else:
   text=Path(a.files[0]).read_text();packet=None if a.command=='csv-plan'else json.loads(text)
   if a.command=='csv-plan':out=csv_plan(text)
   elif a.command=='lint-plan':
    errors=lint_plan(packet);out={'valid':not errors,'errors':errors,'network_calls':0};print(json.dumps(out,ensure_ascii=False,indent=2));return 1 if errors else 0
   elif a.command=='redact-log':out=redact_log(packet)
   else:out=route(packet)
  print(json.dumps(out,ensure_ascii=False,indent=2));return 0
 except(OSError,ValueError,TypeError,csv.Error)as e:print(json.dumps({'error':str(e),'network_calls':0}));return 1
if __name__=='__main__':raise SystemExit(main())
