# -*- coding: utf-8 -*-
import xbmc
import xbmcgui
import xbmcvfs

ADDON_ID = 'plugin.program.dekivas.km6audiotest'
XML = (
    '<?xml version="1.0" encoding="utf-8"?>\n'
    '<advancedsettings>\n'
    '  <audio>\n'
    '    <superviseaudiodelay>true</superviseaudiodelay>\n'
    '  </audio>\n'
    '</advancedsettings>\n'
)

def log(message):
    xbmc.log('[DekivaS KM6 Audio Test] ' + message, xbmc.LOGINFO)

def read_file(path):
    f = xbmcvfs.File(path, 'r')
    try:
        return f.read()
    finally:
        f.close()

def write_file(path, content):
    f = xbmcvfs.File(path, 'w')
    try:
        f.write(content)
    finally:
        f.close()

def main():
    path = xbmcvfs.translatePath('special://userdata/advancedsettings.xml')
    dialog = xbmcgui.Dialog()

    if xbmcvfs.exists(path):
        try:
            current = read_file(path)
        except Exception as exc:
            dialog.ok('DekivaS KM6 Audio Test', 'Ne mogu da procitam postojeći advancedsettings.xml.', str(exc))
            return

        if current.strip() != XML.strip():
            dialog.ok(
                'DekivaS KM6 Audio Test',
                'Postoji advancedsettings.xml koji nije napravio ovaj test.',
                'Nisam ga menjao da ne bih poremetio postojeća podešavanja.'
            )
            return

        if dialog.yesno(
            'DekivaS KM6 Audio Test',
            'Dijagnostička postavka je već aktivna.',
            'Da li želiš da je uklonim?'
        ):
            if xbmcvfs.delete(path):
                dialog.ok('DekivaS KM6 Audio Test', 'Test postavka je uklonjena.', 'Restartuj Kodi da bi promena važila.')
                log('Diagnostic advancedsettings.xml removed.')
            else:
                dialog.ok('DekivaS KM6 Audio Test', 'Nisam uspeo da uklonim test fajl.')
        return

    try:
        write_file(path, XML)
        log('Diagnostic advancedsettings.xml created.')
        if dialog.yesno(
            'DekivaS KM6 Audio Test',
            'Dijagnostički fajl je napravljen.',
            'Kodi mora da se restartuje da bi ga učitao.',
            'Restartovati Kodi sada?'
        ):
            xbmc.executebuiltin('RestartApp')
    except Exception as exc:
        log('ERROR: ' + str(exc))
        dialog.ok('DekivaS KM6 Audio Test', 'Nisam uspeo da napravim dijagnostički fajl.', str(exc))

if __name__ == '__main__':
    main()
