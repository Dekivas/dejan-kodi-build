DekivaS KM6 Audio Test 1.0.0

Install this add-on from the DekivaS Kodi repository and launch it from Program add-ons.

First launch:
- Creates userdata/advancedsettings.xml only if no such file already exists.
- Requests a Kodi restart so the diagnostic setting is loaded.

Second launch:
- Offers to remove the exact diagnostic file created by this add-on.
- Does not overwrite or remove a pre-existing advancedsettings.xml.

Diagnostic setting:
  <audio>
    <superviseaudiodelay>true</superviseaudiodelay>
  </audio>

This is a reversible diagnostic test, not a guaranteed audio fix.
