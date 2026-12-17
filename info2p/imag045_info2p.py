"""
Metadata for two-photon imaging session

Each new session should include the following paramters:
subject: in standard jaralab format.
date: YYYYMMDD
session: 3-digit number incremented by Scanbox (as string)
fps: frame rate shown in Scanbox.
magnification: shown in Scanbox.
depth: in microns w.r.t. brain surface (calculated from knobby numbers)
angle: actual objective angle set (even if later it was zeroed).
laserPower: percentage shown by Scanbox.
wavelength: laser wavelength.
nFrames: total number of frames collected.
sessionLabel: arbitrary name for the type of session you recorded.
paradigm: name of taskontrol paradigm used during the session.

NOTE: when you save the stimulus/behavior data via the taskontrol paradigm
      make sure you name the file with the format: SUBJECT_PARADIGM_DATE_SESSION.h5
      For example: test000_am_tuning_20260401_001.h5
"""


from requests import session


subject = 'imag045'
sessions = []



newSession = {'subject':subject, 'date':'20261124','session': '000', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 171.97, 'angle': 42.37,
              'laserPower': 34,'wavelength': 920, 'nFrames': 7550,
              'brainArea': 'A1_lowFreq', 'sessionLabel': 'pure_tones_72dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag045_20261105_150800
#320 trials
#72 dB SPL
#BF modes 3641 and 9884
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=7550
#session start at 10:42 am

newSession = {'subject':subject, 'date':'20261124','session': '001', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 171.97, 'angle': 42.37,
              'laserPower': 34,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A1_lowFreq', 'sessionLabel': 'band_noise_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag045_20261105_150800
#350 trials
#70 dB SPL
#center freq 3641 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 11:22 am

newSession = {'subject':subject, 'date':'20261124','session': '002', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 171.97, 'angle': 42.37,
              'laserPower': 34,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A1_lowFreq', 'sessionLabel': 'noise_pair_62dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag045_20261105_150800
#350 trials
#62 dB SPL
#center freq 3641 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 11:37 am

newSession = {'subject':subject, 'date':'20261124','session': '003', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 171.97, 'angle': 42.37,
              'laserPower': 34,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'A1_lowFreq', 'sessionLabel': 'chord_tones_68dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag045_20261105_150800
#250 trials
#68 dB SPL
#F0 3641 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 12:00 pm

newSession = {'subject':subject, 'date':'20261124','session': '004', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 171.97, 'angle': 42.37,
              'laserPower': 34,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A1_lowFreq', 'sessionLabel': 'band_noise_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag045_20261105_150800
#350 trials
#70 dB SPL
#center freq 9884 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 12:20 pm

newSession = {'subject':subject, 'date':'20261124','session': '005', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 171.97, 'angle': 42.37,
              'laserPower': 35,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A1_lowFreq', 'sessionLabel': 'noise_pair_62dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag045_20261105_150800
#350 trials
#62 dB SPL
#center freq 9884 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 12:36 pm

newSession = {'subject':subject, 'date':'20261124','session': '006', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 171.97, 'angle': 42.37,
              'laserPower': 36,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'A1_lowFreq', 'sessionLabel': 'chord_tones_68dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag045_20261105_150800
#250 trials
#68 dB SPL
#F0 8000 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 12:49 pm

newSession = {'subject':subject, 'date':'20261124','session': '007', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 171.97, 'angle': 42.37,
              'laserPower': 37,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A1_lowFreq', 'sessionLabel': 'fm_sounds_frange_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag045_20261105_150800
#350 trials
#70 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 1:05 pm
#8 kHz center, 6 octave range

newSession = {'subject':subject, 'date':'20261124','session': '008', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 171.97, 'angle': 42.37,
              'laserPower': 38,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'A1_lowFreq', 'sessionLabel': 'am_noise_68dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag045_20261105_150800
#250 trials
#68 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 1:19 pm

newSession = {'subject':subject, 'date':'20261124','session': '009', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 171.97, 'angle': 42.37,
              'laserPower': 40,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A1_lowFreq', 'sessionLabel': 'fading_noise_45_75dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag045_20261105_150800
#350 trials
#45 to 75 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 1:30 pm
#aborted due to sound server error

newSession = {'subject':subject, 'date':'20261124','session': '010', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 171.97, 'angle': 42.37,
              'laserPower': 40,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A1_lowFreq', 'sessionLabel': 'fading_noise_45_75dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag045_20261105_150800
#350 trials
#45 to 75 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 1:34 pm
#redo of session 009 - use this one instead

newSession = {'subject':subject, 'date':'20261217','session': '000', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 176.2, 'angle': 44.18,
              'laserPower': 34,'wavelength': 920, 'nFrames': 7550,
              'brainArea': 'AAF_lowFreq', 'sessionLabel': 'pure_tones_72dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag045_20261208_125742
#320 trials
#72 dB SPL
#BF modes 
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=7550
#session start at 10:14 am
#no sound responsive cells, maybe that WF low freq peak here is artifact?

newSession = {'subject':subject, 'date':'20261217','session': '001', 'FOV#':1,
              'fps': 9.96, 'magnification': 2.0, 'depth': 181.86, 'angle': 44.18,
              'laserPower': 34,'wavelength': 920, 'nFrames': 7550,
              'brainArea': 'AAF_lowFreq', 'sessionLabel': 'pure_tones_72dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag045_20261208_125742
#320 trials
#72 dB SPL
#BF mode at 9884 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=7550
#session start at 10:45 am

newSession = {'subject':subject, 'date':'20261217','session': '002', 'FOV#':1,
              'fps': 9.96, 'magnification': 2.0, 'depth': 181.86, 'angle': 44.18,
              'laserPower': 34,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'AAF_lowFreq', 'sessionLabel': 'band_noise_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag045_20261208_125742
#350 trials
#70 dB SPL
#center freq 9884 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 11:23 am

newSession = {'subject':subject, 'date':'20261217','session': '003', 'FOV#':1,
              'fps': 9.96, 'magnification': 2.0, 'depth': 181.86, 'angle': 44.18,
              'laserPower': 34,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'AAF_lowFreq', 'sessionLabel': 'noise_pair_62dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag045_20261208_125742
#350 trials
#62 dB SPL
#center freq 9884 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 11:38 am
#accidentally exited sound_tuning.py before 2p acquisition was done but after sound presentation finished.

newSession = {'subject':subject, 'date':'20261217','session': '004', 'FOV#':1,
              'fps': 9.96, 'magnification': 2.0, 'depth': 181.86, 'angle': 44.18,
              'laserPower': 34,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'AAF_lowFreq', 'sessionLabel': 'chord_tones_68dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag045_20261208_125742
#250 trials
#68 dB SPL
#F0 9884 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 11:53 am

newSession = {'subject':subject, 'date':'20261217','session': '005', 'FOV#':1,
              'fps': 9.96, 'magnification': 2.0, 'depth': 181.86, 'angle': 44.18,
              'laserPower': 34,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'AAF_lowFreq', 'sessionLabel': 'fm_sounds_frange_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag045_20261208_125742
#350 trials
#70 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 12:03 pm

newSession = {'subject':subject, 'date':'20261217','session': '006', 'FOV#':1,
              'fps': 9.96, 'magnification': 2.0, 'depth': 181.86, 'angle': 44.18,
              'laserPower': 34,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'AAF_lowFreq', 'sessionLabel': 'am_noise_68dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag045_20261208_125742
#250 trials
#68 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 12:18 pm

newSession = {'subject':subject, 'date':'20261217','session': '007', 'FOV#':1,
              'fps': 9.96, 'magnification': 2.0, 'depth': 181.86, 'angle': 44.18,
              'laserPower': 35,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'AAF_lowFreq', 'sessionLabel': 'fading_noise_45_75dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag045_20261208_125742
#350 trials
#45 to 75 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 12:28 pm
#added gel after this session, before moving to FOV2. Did not remove objective from focal plane.

newSession = {'subject':subject, 'date':'20261217','session': '008', 'FOV#':2,
              'fps': 9.96, 'magnification': 2.0, 'depth': 128.23, 'angle': 44.18,
              'laserPower': 31,'wavelength': 920, 'nFrames': 7550,
              'brainArea': 'AAF_highFreq', 'sessionLabel': 'pure_tones_72dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag045_20261208_125742
#320 trials
#71.4 dB SPL
#BF mode at 
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=7550
#session start at 12:46 pm

newSession = {'subject':subject, 'date':'20261217','session': '009', 'FOV#':3,
              'fps': 9.96, 'magnification': 2.0, 'depth': 147.62, 'angle': 44.18,
              'laserPower': 35,'wavelength': 920, 'nFrames': 7550,
              'brainArea': 'AAF_highFreq', 'sessionLabel': 'pure_tones_72dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag045_20261208_125742
#320 trials
#72 dB SPL
#BF mode at 
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=7550
#session start at 1:13 pm

newSession = {'subject':subject, 'date':'20261217','session': '010', 'FOV#':4,
              'fps': 9.96, 'magnification': 2.0, 'depth': 192.12, 'angle': 44.18,
              'laserPower': 35,'wavelength': 920, 'nFrames': 7550,
              'brainArea': 'AAF_highFreq', 'sessionLabel': 'pure_tones_72dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag045_20261208_125742
#320 trials
#72 dB SPL
#BF mode at 
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=7550
#session start at 1:42 pm
#still no BF cells!

newSession = {'subject':subject, 'date':'20261217','session': '011', 'FOV#':4,
              'fps': 9.96, 'magnification': 2.0, 'depth': 192.12, 'angle': 44.18,
              'laserPower': 35,'wavelength': 920, 'nFrames': 7550,
              'brainArea': 'AAF_highFreq', 'sessionLabel': 'pure_tones_72dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag045_20261208_125742
#320 trials
#72 dB SPL
#BF mode at 
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=7550
#session start at 2:13 pm
#ran after restarting sound server and checking status of mouse

