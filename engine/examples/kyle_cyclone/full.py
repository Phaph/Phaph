import sys,json,time,uuid,os; sys.path.insert(0,'/app'); sys.path.insert(0,'/app/engine')
os.environ['LEVELING']='1'
from api.app import ENGINE_VERSION, run_guide
from gear import STAGE_DEFS
spec=json.load(open('/w/cyc/'+sys.argv[1])); spec['anchor_support']='Efficiency II'
src="Kyle's request 2026-12-22: Cyclone Gemling Legionnaire built around his own sword"
req={"spec":spec,"stages":list(STAGE_DEFS),"source":src}
t0=time.time(); res=run_guide(req)
row={"id":uuid.uuid4().hex,"cache_key":"kyle-cyclone-"+sys.argv[1],"kind":"guide","client":"provisional","status":"done",
"request":json.dumps(req),"result":json.dumps(res),"error":None,"created":t0,"started":t0,"finished":time.time(),
"game_patch":"1_0_provisional","pob_version":"provisional: PoB 0.26.0 (1.0 release), engine "+ENGINE_VERSION+" + own-item anchors","engine_version":ENGINE_VERSION}
open('/w/cyc/row_'+sys.argv[1],'w').write(json.dumps(row)); print('done',time.time()-t0)
