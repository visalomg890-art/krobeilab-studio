"""Local-only setup wizard. Never sends credentials to the web UI."""
import os, sys, json, getpass, subprocess, webbrowser, threading, urllib.request, time, shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parent
CONFIG=Path.home()/'.krobeilab'/'api-settings.json'
FIELDS=('FAL_KEY','AZURE_SPEECH_KEY','AZURE_SPEECH_REGION','AZURE_TRANSLATOR_KEY','AZURE_TRANSLATOR_REGION')

def main():
    if '--forget' in sys.argv:
        CONFIG.unlink(missing_ok=True); print('Saved API settings removed.'); return
    saved={}
    if CONFIG.exists() and '--setup' not in sys.argv:
        try:
            saved=json.loads(CONFIG.read_text(encoding='utf-8'))
            if not isinstance(saved,dict): saved={}
        except (OSError,ValueError): pass
    env=os.environ.copy()
    print('\nKROBEILAB STUDIO v4.3 | Local AI Setup\nKeys stay on this computer and are never printed by the launcher.\nPaid API calls may charge your provider account.\n')
    vals={}
    for name in FIELDS:
        previous=env.get(name) or saved.get(name,'')
        if previous and '--setup' not in sys.argv:
            vals[name]=previous; print(name+': configured'); continue
        if name.endswith('_REGION'):
            vals[name]=input(name+' [southeastasia]: ').strip() or 'southeastasia'
        else:
            vals[name]=getpass.getpass(name+' (Enter to skip): ').strip()
    if any(vals.get(k) for k in FIELDS if k.endswith('_KEY')) and (not saved or '--setup' in sys.argv):
        if input('Save settings locally for next launch? (unencrypted, private user folder) [y/N]: ').strip().lower()=='y':
            CONFIG.parent.mkdir(mode=0o700,parents=True,exist_ok=True)
            fd=os.open(str(CONFIG),os.O_WRONLY|os.O_CREAT|os.O_TRUNC,0o600)
            with os.fdopen(fd,'w',encoding='utf-8') as f: json.dump(vals,f)
            if os.name!='nt': CONFIG.chmod(0o600)
            print('Saved to your user folder. Use RESET_API_SETTINGS to remove it.')
    env.update(vals)
    env.update(BIND_HOST='127.0.0.1',PORT='8765',SITE_ORIGIN='http://127.0.0.1:8765',ENABLE_GUEST_VIDEO='1' if vals['FAL_KEY'] else '0',ENABLE_GUEST_VOICE='1' if all(vals[k] for k in FIELDS[1:]) else '0')
    print('fal.ai:', 'configured' if env['ENABLE_GUEST_VIDEO']=='1' else 'disabled')
    print('Azure AI:', 'configured' if env['ENABLE_GUEST_VOICE']=='1' else 'disabled')
    if not (shutil.which('ffmpeg') and shutil.which('ffprobe')): print('FFmpeg not found: video dubbing requires FFmpeg on PATH.')
    proc=subprocess.Popen([sys.executable,str(ROOT/'server.py')],cwd=ROOT,env=env)
    try:
        for _ in range(60):
            if proc.poll() is not None: raise SystemExit('Server failed to start. Check the message above.')
            try:
                with urllib.request.urlopen('http://127.0.0.1:8765/health',timeout=.5) as r:
                    if r.status==200: webbrowser.open('http://127.0.0.1:8765/'); break
            except OSError: pass
            time.sleep(.2)
        print('Open http://127.0.0.1:8765/ in Chrome or Edge. Keep this window open.')
        proc.wait()
    except KeyboardInterrupt: pass
    finally:
        if proc.poll() is None: proc.terminate(); proc.wait()
if __name__=='__main__': main()
