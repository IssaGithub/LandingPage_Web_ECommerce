"""Publish only the two reviewed WES policy pages. Run from the static site root."""
from pathlib import Path
import tempfile, hashlib, os, shutil, urllib.request, time
SITE='https://wes-zaytoun.de/'
SOURCE='https://raw.githubusercontent.com/IssaGithub/LandingPage_Web_ECommerce/b1ecae6ad76b6fbd8d34464681ceedf5b637c8ce/privacy-release/'
pages={'de/datenschutz/':'4b7efa7c4871b46171e52ed1bbd6337ca436cbcf534ab79ac9061f3c239e80c3',
       'en/privacy/':'32180a69200936f7740c9e913d1dec6109ff03f43dadc3679cd84ea2f520d45f'}
def get(url):
    with urllib.request.urlopen(url,timeout=15) as f:
        if f.geturl().split('?')[0]!=url.split('?')[0]: raise ValueError('Unexpected redirect')
        return f.read(5000000)
def live(path):
    return get(SITE+path+'?check='+str(time.time_ns()))
def replace(p,b):
    with tempfile.NamedTemporaryFile(dir=p.parent,delete=False) as t:
        t.write(b)
        t.flush()
        os.fsync(t.fileno())
    try:
        s=p.stat()
        os.chown(t.name,s.st_uid,s.st_gid)
        os.chmod(t.name,s.st_mode & 0o777)
        os.replace(t.name,p)
    finally:
        Path(t.name).unlink(missing_ok=True)
def main():
    old,new={},{}
    for path,sha in pages.items():
        p=Path(path)/'index.html'
        if p.resolve()!=Path.cwd()/p or not p.is_file(): raise ValueError(path)
        old[p]=p.read_bytes()
        if old[p]!=live(path): raise ValueError('Public version differs: '+path)
        print('Matched live page',path,flush=True)
        new[p]=get(SOURCE+path[:2]+'.html')
        if hashlib.sha256(new[p]).hexdigest()!=sha: raise ValueError('Release mismatch')
    backup=Path(tempfile.mkdtemp(prefix='wes-policy-',dir=Path.home()))
    print('Backup',backup,flush=True)
    for p in old:
        (backup/p.parent).mkdir(parents=True)
        shutil.copy2(p,backup/p)
        if (backup/p).read_bytes()!=old[p]: raise ValueError('Backup mismatch')
    changed=[]
    try:
        for p in old:
            if p.read_bytes()!=old[p]: raise ValueError('Concurrent update')
            replace(p,new[p])
            changed.append(p)
        for path in pages:
            if live(path)!=new[Path(path)/'index.html']: raise ValueError('Live check failed')
    except BaseException:
        for p in changed:
            if p.read_bytes()==new[p]: replace(p,old[p])
        raise
    print('Verified both pages')
if __name__=='__main__': main()
