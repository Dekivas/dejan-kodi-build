# -*- coding: utf-8 -*-
import json
import os
import xbmc
import xbmcaddon
import xbmcgui
import xbmcvfs

ADDON = xbmcaddon.Addon()
SETTING = 'lookandfeel.skin'
TARGET_SKIN = 'skin.estuary'
BACKUP = xbmcvfs.translatePath(ADDON.getAddonInfo('profile') + 'skin-backup.json')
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
            if DIALOG.yesno('DekivaS KM6 Audio Test 1.0.2',
                            'Privremeni test sa Kodi Estuary skinom je aktivan.',
                            'Da li želiš da vratim prethodni skin?'):
                previous = read_backup()
                result = rpc('Settings.SetSettingValue',
                             {'setting': SETTING, 'value': previous})
                if result:
                    xbmcvfs.delete(BACKUP)
                    DIALOG.ok('DekivaS KM6 Audio Test',
                              'Prethodni skin je vraćen.',
                              'Ako Kodi ne promeni izgled odmah, restartuj Kodi.')
                else:
                    DIALOG.ok('DekivaS KM6 Audio Test',
                              'Kodi nije prihvatio vraćanje prethodnog skina.')
            return

        current = rpc('Settings.GetSettingValue', {'setting': SETTING})
        if not isinstance(current, dict) or 'value' not in current:
            raise RuntimeError('Kodi nije vratio trenutno podešavanje ' + SETTING)
        previous = current['value']

        if previous == TARGET_SKIN:
            DIALOG.ok('DekivaS KM6 Audio Test',
                      'Već je aktivan Kodi Estuary skin.',
                      'Ovaj test ne može da promeni skin.')
            return

        # Save the original skin before attempting the change.
        save_backup(previous)
        result = rpc('Settings.SetSettingValue',
                     {'setting': SETTING, 'value': TARGET_SKIN})
        if result:
            DIALOG.ok('DekivaS KM6 Audio Test 1.0.2',
                      'Privremeno je izabran standardni Kodi Estuary skin.',
                      'Restartuj Kodi, pa proveri da li se prekidi zvuka i dalje javljaju.',
                      'Ponovo pokreni ovaj dodatak da vratiš DekivaS skin.')
        else:
            xbmcvfs.delete(BACKUP)
            DIALOG.ok('DekivaS KM6 Audio Test',
                      'Kodi nije prihvatio promenu skina.')
    except Exception as exc:
        xbmc.log('[DekivaS KM6 Audio Test] ERROR: ' + str(exc), xbmc.LOGERROR)
        DIALOG.ok('DekivaS KM6 Audio Test', 'Test nije mogao da se izvrši.', str(exc))

if __name__ == '__main__':
    main()
