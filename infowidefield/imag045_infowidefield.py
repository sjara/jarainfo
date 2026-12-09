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

subject = 'imag045'
signalType = 'GCaMP8m'
sessions = []


newSession = {'subject':subject, 'date':'20261105', 'time': '124433', 'suffix':'EDV',
              'sessionLabel': 'intensitytoneTrains', 'signalType':signalType, 
              'LED':6, 'depth':300, 'frequencies':[3,15.5,28], 'intensities':[60,55,60],
              'paradigm':'widefield_mapping'}
sessions.append(newSession)
#5700 fr, 150 trials, session 000
#zoomed in 300 microns past where blood vessels were most clear
#used 6 LED
#test sequence before full mapping

newSession = {'subject':subject, 'date':'20261105', 'time': '144933', 'suffix':'EDV',
              'sessionLabel': 'intensitytoneTrains', 'signalType':signalType, 
              'LED':6, 'depth':300, 'frequencies':[3,4.8,7.5,12,18.5,30], 'intensities':[60,55,50,45,50,60],
              'paradigm':'widefield_mapping'}
sessions.append(newSession)
#11400 fr, 150 trials, session 001
#testing a full frequency sweep

newSession = {'subject':subject, 'date':'20261105', 'time': '150800', 'suffix':'EDV',
              'sessionLabel': 'intensitytoneTrains', 'signalType':signalType, 
              'LED':6, 'depth':300, 'frequencies':[3,4.8,7.5,12,18.5,30], 'intensities':[65,55,55,50,55,65],
              'paradigm':'widefield_mapping'}
sessions.append(newSession)
#11400 fr, 150 trials, session 002
#testing a full frequency sweep a second time with slightly higher intesnsities

newSession = {'subject':subject, 'date':'20261116', 'time': '102350', 'suffix':'EDV',
              'sessionLabel': 'intensitytoneTrains', 'signalType':signalType, 
              'LED':6, 'depth':300, 'frequencies':[3,4.8,7.5,12,18.5,30], 'intensities':[60,55,50,45,50,60],
              'paradigm':'widefield_mapping'}
sessions.append(newSession)
#11400 fr, 150 trials, session 000
#testing the same frequency sweep as before to compare across a week of time

newSession = {'subject':subject, 'date':'20261116', 'time': '104345', 'suffix':'EDV',
              'sessionLabel': 'intensitytoneTrains', 'signalType':signalType, 
              'LED':6, 'depth':300, 'frequencies':[3,4.8,7.5,10,12,18.5,22.5,26,30], 'intensities':[70,60,60,55,50,60,60,65,70],
              'paradigm':'widefield_mapping'}
sessions.append(newSession)
#17100 fr, 450 trials, session 001
#running same set of frequencies and intensities to compare to other mice
#ran too many trials, don't use data, retesting

newSession = {'subject':subject, 'date':'20261116', 'time': '110309', 'suffix':'EDV',
              'sessionLabel': 'intensitytoneTrains', 'signalType':signalType, 
              'LED':6, 'depth':300, 'frequencies':[3,4.8,7.5,10,12,18.5,22.5,26,30], 'intensities':[70,60,60,55,50,60,60,65,70],
              'paradigm':'widefield_mapping'}
sessions.append(newSession)
#17100 fr, 450 trials, session 002
#running same set of frequencies and intensities to compare to other mice
#PCO software got hung up at 99%, going to see if that matters for the data

newSession = {'subject':subject, 'date':'20261204', 'time': '151046', 'suffix':'EDV',
              'sessionLabel': 'intensitytoneTrains', 'signalType':signalType, 
              'LED':6, 'depth':300, 'frequencies':[3,4.8,7.5,10,12,18.5,22.5,26,30], 'intensities':[70,60,60,55,50,60,60,65,70],
              'paradigm':'widefield_mapping'}
sessions.append(newSession)
#17100 fr, 450 trials, session 000
#running same set of frequencies and intensities to compare to previous sessions

newSession = {'subject':subject, 'date':'20261208', 'time': '114628', 'suffix':'EDV',
              'sessionLabel': 'intensitytoneTrains', 'signalType':signalType, 
              'LED':6, 'depth':300, 'frequencies':[22,22,22,30,30,30,42,42,42], 'intensities':[45,55,65,45,55,65,45,55,65],
              'paradigm':'widefield_mapping'}
sessions.append(newSession)
#17100 fr, 450 trials, session 000
#testing the high frequency range with 3x3 grid of intensities and frequencies

newSession = {'subject':subject, 'date':'20261208', 'time': '121813', 'suffix':'EDV',
              'sessionLabel': 'intensitytoneTrains', 'signalType':signalType, 
              'LED':6, 'depth':300, 'frequencies':[8.5,8.5,8.5,12,12,12,17,17,17], 'intensities':[35,45,55,30,40,50,35,45,55],
              'paradigm':'widefield_mapping'}
sessions.append(newSession)
#17100 fr, 450 trials, session 001
#testing the mid frequency range with 3x3 grid of intensities and frequencies
#session failed, incorrect max triggers were inputed into the TimeStamper

newSession = {'subject':subject, 'date':'20261208', 'time': '123456', 'suffix':'EDV',
              'sessionLabel': 'intensitytoneTrains', 'signalType':signalType, 
              'LED':6, 'depth':300, 'frequencies':[8.5,8.5,8.5,12,12,12,17,17,17], 'intensities':[35,45,55,30,40,50,35,45,55],
              'paradigm':'widefield_mapping'}
sessions.append(newSession)
#17100 fr, 450 trials, session 001
#testing the mid frequency range with 3x3 grid of intensities and frequencies

newSession = {'subject':subject, 'date':'20261208', 'time': '125742', 'suffix':'EDV',
              'sessionLabel': 'intensitytoneTrains', 'signalType':signalType, 
              'LED':6, 'depth':300, 'frequencies':[3,17,30], 'intensities':[65,55,55],
              'paradigm':'widefield_mapping'}
sessions.append(newSession)
#5700 fr, 150 trials, session 002
#after idendifying a good low, med, high frequency/intensity, we are testing just those three

ewSession = {'subject':subject, 'date':'20261208', 'time': '130818', 'suffix':'EDV',
              'sessionLabel': 'intensitytoneTrains', 'signalType':signalType, 
              'LED':6, 'depth':300, 'frequencies':[3,17,30], 'intensities':[70,55,55],
              'paradigm':'widefield_mapping'}
sessions.append(newSession)
#5700 fr, 150 trials, session 002
#wasn't satisfied with the last recording so the low frequency intesnsity was increased