import base64, glob, os
base=os.path.dirname(os.path.abspath(__file__))
for pat in (os.path.join(base,'*.b64'), os.path.join(base,'..','web','image','*.b64')):
    for f in glob.glob(pat):
        open(f[:-4],'wb').write(base64.b64decode(open(f,'rb').read()))
        os.remove(f)
