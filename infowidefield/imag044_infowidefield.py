"""
Metadata for widefield imaging sessions.

--- SESSION PARAMETERS ---
subject: animal name.
date: in ISO format (YYYYMMDD).
time: in 24hr format (hhmmss).
suffix: experimenter initials, e.g., 'SJ'.
sessionLabel: short string that describes the session, e.g., '3_freq_mapping', '28kHz_mapping'.
signalType: imaging type, e.g, 'GCaMP6f', 'GCaMP8mSoma', 'intrinsic', 'flavoprotein', etc.
LED: LED intensity setting. A number from 0-8, matching the position of the LED knob.
depth: imaging depth from brain surface (in microns).
paradigm: name of the experimental paradigm used in the session.

-- Optional parameters --
frequencies: list of frequencies used in the session (in kHz), if applicable, e.g., [3, 32].
intensities: list of sound intensities used (in dB SPL), if applicable, e.g., [70, 80].
iso: percentage of isoflurane. Default is None for no anesthesia.
oxy: oxygen flow rate. Default is None for no anesthesia.
"""

subject = 'imag044'
signalType = 'GCaMP8m'
sessions = []


newSession = {'subject':subject, 'date':'20261103', 'time': '124433', 'suffix':'EDV',
              'sessionLabel': 'intensitytoneTrains', 'signalType':signalType, 
              'LED':7, 'depth':200, 'frequencies':[4,12,32], 'intensities':[72,68,80],
              'paradigm':'widefield_mapping'}
sessions.append(newSession)
#5700 fr, 150 trials, session 000
#zoomed in 200 microns past where blood vessels were most clear
#used 7 LED
#ventromedial window dark, likely blood clot

newSession = {'subject':subject, 'date':'20261103', 'time': '124956', 'suffix':'EDV',
              'sessionLabel': 'intensitytoneTrains', 'signalType':signalType, 
              'LED':7, 'depth':200, 'frequencies':[3,15.5,28], 'intensities':[72,68,80],
              'paradigm':'widefield_mapping'}
sessions.append(newSession)
#5700 fr, 150 trials, session 001
#zoomed in 200 microns past where blood vessels were most clear
#used 7 LED
#ventromedial window dark, likely blood clot

newSession = {'subject':subject, 'date':'20261110', 'time': '120812', 'suffix':'EDV',
              'sessionLabel': 'intensitytoneTrains', 'signalType':signalType, 
              'LED':8, 'depth':300, 'frequencies':[3,15.5,28], 'intensities':[60,55,60],
              'paradigm':'widefield_mapping'}
sessions.append(newSession)
#5700 fr, 150 trials, session 000
#zoomed in 300 microns past where blood vessels were most clear
#used 8 LED
#test sequence before full mapping

newSession = {'subject':subject, 'date':'20261110', 'time': '123426', 'suffix':'EDV',
              'sessionLabel': 'intensitytoneTrains', 'signalType':signalType, 
              'LED':8, 'depth':300, 'frequencies':[3,4.8,7.5,10,12,18.5,22.5,26,30], 'intensities':[70,60,60,55,50,60,60,65,70],
              'paradigm':'widefield_mapping'}
sessions.append(newSession)
#17100 fr, 450 trials, session 001
#testing a full frequency range with 9 total frequencies
#using upper end of intensity ranges

newSession = {'subject':subject, 'date':'20261110', 'time': '130331', 'suffix':'EDV',
              'sessionLabel': 'intensitytoneTrains', 'signalType':signalType, 
              'LED':8, 'depth':300, 'frequencies':[3,4.8,7.5,10,12,18.5,22.5,26,30], 'intensities':[70,60,60,55,50,60,60,65,70],
              'paradigm':'widefield_mapping'}
sessions.append(newSession)
#17100 fr, 450 trials, session 002
#running same set of frequencies and intensities again as sanity check

newSession = {'subject':subject, 'date':'20261210', 'time': '132217', 'suffix':'EDV',
              'sessionLabel': 'intensitytoneTrains', 'signalType':signalType, 
              'LED':8, 'depth':300, 'frequencies':[8.5,8.5,8.5,12,12,12,17,17,17], 'intensities':[35,45,55,30,40,50,35,45,55],
              'paradigm':'widefield_mapping'}
sessions.append(newSession)
#17100 fr, 450 trials, session 000
#testing the medium frequency range with 3x3 grid of intensities and frequencies to get good mid freq poles

newSession = {'subject':subject, 'date':'20261210', 'time': '134944', 'suffix':'EDV',
              'sessionLabel': 'intensitytoneTrains', 'signalType':signalType, 
              'LED':8, 'depth':300, 'frequencies':[22,22,22,30,30,30,42,42,42], 'intensities':[45,55,65,45,55,65,50,60,70],
              'paradigm':'widefield_mapping'}
sessions.append(newSession)
#17100 fr, 450 trials, session 001
#testing the high frequency range with 3x3 grid of intensities and frequencies to get good high freq poles

newSession = {'subject':subject, 'date':'20261210', 'time': '141613', 'suffix':'EDV',
              'sessionLabel': 'intensitytoneTrains', 'signalType':signalType, 
              'LED':8, 'depth':300, 'frequencies':[3,22,30], 'intensities':[70,55,75],
              'paradigm':'widefield_mapping'}
sessions.append(newSession)
#5700 fr, 150 trials, session 002
#testing a 3 frequency session with low, mid, and high frequencies to see if the map is consistent with the previous sessions

newSession = {'subject':subject, 'date':'20261210', 'time': '142811', 'suffix':'EDV',
              'sessionLabel': 'intensitytoneTrains', 'signalType':signalType, 
              'LED':8, 'depth':300, 'frequencies':[5,22,30], 'intensities':[70,55,75],
              'paradigm':'widefield_mapping'}
sessions.append(newSession)
#5700 fr, 150 trials, session 003
#testing a 3 frequency session with a higher low

newSession = {'subject':subject, 'date':'20261210', 'time': '143846', 'suffix':'EDV',
              'sessionLabel': 'intensitytoneTrains', 'signalType':signalType, 
              'LED':8, 'depth':300, 'frequencies':[4,22,30], 'intensities':[60,55,75],
              'paradigm':'widefield_mapping'}
sessions.append(newSession)
#5700 fr, 150 trials, session 004
#testing another 3 frequency session with a slightly lower low frequency to see if the map changes
