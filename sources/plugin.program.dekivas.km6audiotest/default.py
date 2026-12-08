# -*- coding: utf-8 -*-
import json
import os
import xbmc
import xbmcaddon
import xbmcgui
import xbmcvfs

ADDON = xbmcaddon.Addon()
SETTING = 'audiooutput.guisoundmode'
BACKUP = xbmcvfs.translatePath(ADDON.getAddonInfo('profile') + 'guisoundmode-backup.json')
DIALOG = xbmcgui.Dialog()

def rpc(method, params=None):
    payload = {'jsonrpc': '2.0', 'id': 1, 'method': method}
    if params is not None:
        payload['params'] = params
    result = json.loads(xbmc.executeJSONRPC(json.dumps(payload)))
    if 'error' in result:
        raise RuntimeError(result['error'].get('message', str(result['error'])))
    return result.get('result')

def save_backup(value):
    xbmcvfs.mkdirs(os.path.dirname(BACKUP))
    f = xbmcvfs.File(BACKUP, 'w')
    try:
        f.write(json.dumps({'value': value}))
    finally:
        f.close()

def read_backup():
    f = xbmcvfs.File(BACKUP, 'r')
    try:
        return json.loads(f.read()).get('value')
    finally:
        f.close()

def main():
    try:
        if xbmcvfs.exists(BACKUP):
            if DIALOG.yesno('DekivaS KM6 Audio Test 1.0.1',
                            'Test isključenih zvukova menija je aktivan.',
                            'Da li želiš da vratim prethodno podešavanje?'):
                previous = read_backup()
                ok = rpc('Settings.SetSettingValue', {'setting': SETTING, 'value': previous})
                if ok:
                    xbmcvfs.delete(BACKUP)
                    DIALOG.ok('DekivaS KM6 Audio Test', 'Prethodno podešavanje je vraćeno.')
                else:
                    DIALOG.ok('DekivaS KM6 Audio Test', 'Kodi nije prihvatio vraćanje podešavanja.')
            return

        current = rpc('Settings.GetSettingValue', {'setting': SETTING})
        if not isinstance(current, dict) or 'value' not in current:
            raise RuntimeError('Kodi nije vratio trenutnu vrednost ' + SETTING)
        previous = current['value']
        if previous == 0:
            DIALOG.ok('DekivaS KM6 Audio Test', 'Zvukovi menija su već isključeni.', 
                      'Nije potrebna izmena. Proveri reprodukciju.')
            return

        ok = rpc('Settings.SetSettingValue', {'setting': SETTING, 'value': 0})
        if ok:
            save_backup(previous)
            DIALOG.ok('DekivaS KM6 Audio Test 1.0.1',
                      'Zvukovi Kodi menija su privremeno isključeni.',
                      'Odmah proveri da li prekidi zvuka tokom videa i dalje postoje.',
                      'Pokreni isti dodatak ponovo da vratiš prethodno podešavanje.')
        else:
            DIALOG.ok('DekivaS KM6 Audio Test', 'Kodi nije prihvatio izmenu podešavanja.')
    except Exception as exc:
        xbmc.log('[DekivaS KM6 Audio Test] ERROR: ' + str(exc), xbmc.LOGERROR)
        DIALOG.ok('DekivaS KM6 Audio Test', 'Test nije mogao da se izvrši.', str(exc))

if __name__ == '__main__':
    main()
