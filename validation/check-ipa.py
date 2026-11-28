#!/usr/bin/env python3
"""Basic post-build checks for a freshly compiled unsigned IPA."""
import sys, zipfile, plistlib, struct
from pathlib import Path

ipa=Path(sys.argv[1])
with zipfile.ZipFile(ipa) as z:
    assert z.testzip() is None, 'ZIP corruption'
    paths = z.namelist()
    apps = {p.split('/')[1] for p in paths if p.startswith('Payload/') and '.app/' in p and len(p.split('/'))>2}
    assert len(apps)==1, f'Expected one app, got {apps}'
    app=next(iter(apps))
    prefix=f'Payload/{app}/'
    info=plistlib.loads(z.read(prefix+'Info.plist'))
    main_binary=z.read(prefix+info['CFBundleExecutable'])
    assert main_binary[:4] == b'\xcf\xfa\xed\xfe', 'Expected thin Mach-O 64-bit'
    assert struct.unpack_from('<I',main_binary,4)[0] == 0x0100000c, 'Expected ARM64'
    assert any(n.startswith(prefix+'PlugIns/') and n.endswith('.appex/Info.plist') for n in paths), 'Live Activity extension missing'
    assert info['CFBundleIdentifier'] == 'com.frizzlem.sideinstaller', f"Unexpected bundle ID: {info['CFBundleIdentifier']}"
    print('IPA OK: ',ipa.name)
    print('Bundle ID:',info['CFBundleIdentifier'])
    print('Version:',info.get('CFBundleShortVersionString'))
    print('Apple code signature is not included. This is an unsigned artifact.')
