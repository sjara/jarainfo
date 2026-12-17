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


subject = 'imag043'
sessions = []



newSession = {'subject':subject, 'date':'20261110','session': '000', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 167.65, 'angle': 42.26,
              'laserPower': 32,'wavelength': 920, 'nFrames': 7550,
              'brainArea': 'A1_lowFreq', 'sessionLabel': 'pure_tones_72dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#320 trials
#72 dB SPL
#BF modes 3641 and 6629 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=7550
#session start at 10:34 am

newSession = {'subject':subject, 'date':'20261110','session': '001', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 167.65, 'angle': 42.26,
              'laserPower': 32,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A1_lowFreq', 'sessionLabel': 'band_noise_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#350 trials
#70 dB SPL
#center freq 3641 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 11:06 am

newSession = {'subject':subject, 'date':'20261110','session': '002', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 167.65, 'angle': 42.26,
              'laserPower': 32,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A1_lowFreq', 'sessionLabel': 'band_noise_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#350 trials
#70 dB SPL
#center freq 6629 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 11:26 am

newSession = {'subject':subject, 'date':'20261110','session': '003', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 167.65, 'angle': 42.26,
              'laserPower': 34,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A1_lowFreq', 'sessionLabel': 'noise_pair_62dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#350 trials
#62 dB SPL
#center freq 3641 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 11:41 am

newSession = {'subject':subject, 'date':'20261110','session': '004', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 167.65, 'angle': 42.26,
              'laserPower': 34,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A1_lowFreq', 'sessionLabel': 'noise_pair_62dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#350 trials
#62 dB SPL
#center freq 6629 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 11:55 am

newSession = {'subject':subject, 'date':'20261110','session': '005', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 167.65, 'angle': 42.26,
              'laserPower': 35,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'A1_lowFreq', 'sessionLabel': 'chord_tones_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#250 trials
#70 dB SPL
#center freq 3641 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 12:10 pm

newSession = {'subject':subject, 'date':'20261110','session': '006', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 167.65, 'angle': 42.26,
              'laserPower': 35,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'A1_lowFreq', 'sessionLabel': 'chord_tones_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#250 trials
#70 dB SPL
#F0 6629 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 12:26 pm

newSession = {'subject':subject, 'date':'20261110','session': '007', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 167.65, 'angle': 42.26,
              'laserPower': 35,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A1_lowFreq', 'sessionLabel': 'fm_sounds_frange_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#350 trials
#70 dB SPL
#center freq 8000 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 12:41 pm

newSession = {'subject':subject, 'date':'20261110','session': '008', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 167.65, 'angle': 42.26,
              'laserPower': 37,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'A1_lowFreq', 'sessionLabel': 'am_noise_68dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#250 trials
#68 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 12:55 pm

newSession = {'subject':subject, 'date':'20261110','session': '009', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 167.65, 'angle': 42.26,
              'laserPower': 37,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'A1_lowFreq', 'sessionLabel': 'fading_noise_45_75dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#350 trials
#45 to 75 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 1:09 pm

#removed gel, cleaned objective and window, and reapplied gel

newSession = {'subject':subject, 'date':'20261110','session': '010', 'FOV#':1,
              'fps': 9.96, 'magnification': 2.0, 'depth': 188.55, 'angle': 42.26,
              'laserPower': 35,'wavelength': 920, 'nFrames': 7550,
              'brainArea': 'AAF_lowFreq', 'sessionLabel': 'pure_tones_71_4dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#320 trials
#71.4 dB SPL
#BF mode 
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=7550
#session start at 1:32 pm

#too high freq and too few cells in FOV1, so moved a bit anterior and ventral to FOV2

newSession = {'subject':subject, 'date':'20261110','session': '011', 'FOV#':2,
              'fps': 9.96, 'magnification': 2.0, 'depth': 144.32, 'angle': 42.26,
              'laserPower': 33,'wavelength': 920, 'nFrames': 7550,
              'brainArea': 'AAF_lowFreq', 'sessionLabel': 'pure_tones_72dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#320 trials
#72 dB SPL
#BF mode 8260 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=7550
#session start at 2:11 pm

newSession = {'subject':subject, 'date':'20261110','session': '012', 'FOV#':2,
              'fps': 9.96, 'magnification': 2.0, 'depth': 144.32, 'angle': 42.26,
              'laserPower': 33,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'AAF_lowFreq', 'sessionLabel': 'band_noise_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#350 trials
#70 dB SPL
#center freq 8094 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 2:39 pm

newSession = {'subject':subject, 'date':'20261110','session': '013', 'FOV#':2,
              'fps': 9.96, 'magnification': 2.0, 'depth': 144.32, 'angle': 42.26,
              'laserPower': 33,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'AAF_lowFreq', 'sessionLabel': 'noise_pair_62dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#350 trials
#62 dB SPL
#center freq 8094 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 2:54 pm

newSession = {'subject':subject, 'date':'20261110','session': '014', 'FOV#':2,
              'fps': 9.96, 'magnification': 2.0, 'depth': 144.32, 'angle': 42.26,
              'laserPower': 33,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'AAF_lowFreq', 'sessionLabel': 'chord_tones_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#250 trials
#70 dB SPL
#F0 8094 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 3:09 pm

newSession = {'subject':subject, 'date':'20261110','session': '015', 'FOV#':2,
              'fps': 9.96, 'magnification': 2.0, 'depth': 144.32, 'angle': 42.26,
              'laserPower': 33,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'AAF_lowFreq', 'sessionLabel': 'fm_sounds_frange_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#350 trials
#70 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 3:24 pm

newSession = {'subject':subject, 'date':'20261110','session': '016', 'FOV#':2,
              'fps': 9.96, 'magnification': 2.0, 'depth': 144.32, 'angle': 42.26,
              'laserPower': 34,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'AAF_lowFreq', 'sessionLabel': 'am_noise_68dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#350 trials
#68 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 3:39 pm

newSession = {'subject':subject, 'date':'20261110','session': '017', 'FOV#':2,
              'fps': 9.96, 'magnification': 2.0, 'depth': 144.32, 'angle': 42.26,
              'laserPower': 34,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'AAF_lowFreq', 'sessionLabel': 'fading_noise_45_75dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#350 trials
#45 to 75 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 3:50 pm

newSession = {'subject':subject, 'date':'20261112','session': '000', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 406, 'angle': 42.25,
              'laserPower': 48,'wavelength': 920, 'nFrames': 7550,
              'brainArea': 'A1_lowFreq', 'sessionLabel': 'pure_tones_72dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#320 trials
#72 dB SPL
#BF mode 9884 chords, 12740 noise pair and band noise
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=7550
#session start at 10:47 am

newSession = {'subject':subject, 'date':'20261112','session': '001', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 406, 'angle': 42.25,
              'laserPower': 48,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A1_lowFreq', 'sessionLabel': 'band_noise_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#350 trials
#70 dB SPL
#center freq 12740 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 

newSession = {'subject':subject, 'date':'20261112','session': '002', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 406, 'angle': 42.25,
              'laserPower': 54,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A1_lowFreq', 'sessionLabel': 'noise_pair_62dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#350 trials
#62 dB SPL
#center freq 12740 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 11:39 am

#added gel but did not touch or move prep or objective, so FOV is unchanged

newSession = {'subject':subject, 'date':'20261112','session': '003', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 406, 'angle': 42.25,
              'laserPower': 54,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'A1_lowFreq', 'sessionLabel': 'chord_tones_68dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#250 trials
#68 dB SPL
#F0 9884 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 11:54 am

newSession = {'subject':subject, 'date':'20261112','session': '004', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 406, 'angle': 42.26,
              'laserPower': 54,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A1_lowFreq', 'sessionLabel': 'fm_sounds_frange_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#350 trials
#70 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 12:07 pm

newSession = {'subject':subject, 'date':'20261112','session': '005', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 406, 'angle': 42.25,
              'laserPower': 54,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'A1_lowFreq', 'sessionLabel': 'am_noise_68dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#250 trials
#68 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 12:19 pm

newSession = {'subject':subject, 'date':'20261112','session': '006', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 406, 'angle': 42.25,
              'laserPower': 54,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A1_lowFreq', 'sessionLabel': 'fading_noise_45_75dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#350 trials
#45 to 75 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 12:33 pm

newSession = {'subject':subject, 'date':'20261112','session': '007', 'FOV#':1,
              'fps': 9.96, 'magnification': 2.0, 'depth': 340.64, 'angle': 42.25,
              'laserPower': 61,'wavelength': 920, 'nFrames': 7550,
              'brainArea': 'AAF_lowFreq', 'sessionLabel': 'pure_tones_72dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#320 trials
#72 dB SPL
#BF mode not enough cells
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=7550
#session start at 12:58 pm
#only 8 responsive cells, so decided to move to nearby area w/ more cells - toward mid freq AAF, slighly less deep

newSession = {'subject':subject, 'date':'20261112','session': '008', 'FOV#':2,
              'fps': 9.96, 'magnification': 2.0, 'depth': 264.76, 'angle': 42.25,
              'laserPower': 50,'wavelength': 920, 'nFrames': 7550,
              'brainArea': 'AAF_lowFreq', 'sessionLabel': 'pure_tones_72dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#320 trials
#72 dB SPL
#BF mode 8000 kHz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=7550
#session start at 1:28 pm

newSession = {'subject':subject, 'date':'20261112','session': '009', 'FOV#':2,
              'fps': 9.96, 'magnification': 2.0, 'depth': 264.76, 'angle': 42.25,
              'laserPower': 50,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'AAF_lowFreq', 'sessionLabel': 'band_noise_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#350 trials
#70 dB SPL
#center freq 8000 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 1:53 pm

newSession = {'subject':subject, 'date':'20261112','session': '010', 'FOV#':2,
              'fps': 9.96, 'magnification': 2.0, 'depth': 264.76, 'angle': 42.25,
              'laserPower': 51,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'AAF_lowFreq', 'sessionLabel': 'noise_pair_62dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#350 trials
#62 dB SPL
#center freq 8000 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 2:09 pm

newSession = {'subject':subject, 'date':'20261112','session': '011', 'FOV#':2,
              'fps': 9.96, 'magnification': 2.0, 'depth': 264.76, 'angle': 42.25,
              'laserPower': 51,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'AAF_lowFreq', 'sessionLabel': 'chord_tones_68dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#250 trials
#68 dB SPL
#F0 8000 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 2:24 pm

newSession = {'subject':subject, 'date':'20261112','session': '012', 'FOV#':2,
              'fps': 9.96, 'magnification': 2.0, 'depth': 264.76, 'angle': 42.26,
              'laserPower': 53,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'AAF_lowFreq', 'sessionLabel': 'fm_sounds_frange_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#350 trials
#70 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 2:34 pm

newSession = {'subject':subject, 'date':'20261112','session': '013', 'FOV#':2,
              'fps': 9.96, 'magnification': 2.0, 'depth': 264.76, 'angle': 42.25,
              'laserPower': 53,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'AAF_lowFreq', 'sessionLabel': 'am_noise_68dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#250 trials
#68 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 2:49 pm

newSession = {'subject':subject, 'date':'20261112','session': '014', 'FOV#':2,
              'fps': 9.96, 'magnification': 2.0, 'depth': 264.76, 'angle': 42.25,
              'laserPower': 54,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'AAF_lowFreq', 'sessionLabel': 'fading_noise_45_75dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#350 trials
#45 to 75 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 2:59 pm

newSession = {'subject':subject, 'date':'20261118','session': '000', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 209.96, 'angle': 42.25,
              'laserPower': 35,'wavelength': 920, 'nFrames': 7550,
              'brainArea': 'A2_lowFreq', 'sessionLabel': 'pure_tones_72dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#320 trials
#72 dB SPL
#BF modes at 3 and 8 kHz (do 2 runs)
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=7550
#session start at 10:39 am
#red channel: some cells, but many processes

newSession = {'subject':subject, 'date':'20261118','session': '001', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 209.96, 'angle': 42.25,
              'laserPower': 35,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A2_lowFreq', 'sessionLabel': 'band_noise_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#350 trials
#70 dB SPL
#center freq 3000 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 11:07 am

newSession = {'subject':subject, 'date':'20261118','session': '002', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 209.96, 'angle': 42.25,
              'laserPower': 35,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A2_lowFreq', 'sessionLabel': 'noise_pair_62dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#350 trials
#62 dB SPL
#center freq 3000 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 11:23 am

#added gel at top side of meniscus but did not touch or move prep or objective, so FOV is unchanged

newSession = {'subject':subject, 'date':'20261118','session': '003', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 209.96, 'angle': 42.25,
              'laserPower': 37,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'A2_lowFreq', 'sessionLabel': 'chord_tones_68dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#250 trials
#68 dB SPL
#F0 3000 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 11:39 am

newSession = {'subject':subject, 'date':'20261118','session': '004', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 209.96, 'angle': 42.25,
              'laserPower': 38,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A2_lowFreq', 'sessionLabel': 'band_noise_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#350 trials
#70 dB SPL
#center freq 8000 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 11:50 am

newSession = {'subject':subject, 'date':'20261118','session': '005', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 209.96, 'angle': 42.25,
              'laserPower': 38,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A2_lowFreq', 'sessionLabel': 'noise_pair_62dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#350 trials
#62 dB SPL
#center freq 8000 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 12:04 pm

newSession = {'subject':subject, 'date':'20261118','session': '006', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 209.96, 'angle': 42.25,
              'laserPower': 37,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'A2_lowFreq', 'sessionLabel': 'chord_tones_68dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#250 trials
#68 dB SPL
#F0 8000 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 12:19 pm

newSession = {'subject':subject, 'date':'20261118','session': '007', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 209.96, 'angle': 42.25,
              'laserPower': 38,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A2_lowFreq', 'sessionLabel': 'fm_sounds_frange_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#350 trials
#70 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 12:30 pm

newSession = {'subject':subject, 'date':'20261118','session': '008', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 209.96, 'angle': 42.25,
              'laserPower': 38,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'A2_lowFreq', 'sessionLabel': 'am_noise_68dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#250 trials
#68 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 12:45 pm

newSession = {'subject':subject, 'date':'20261118','session': '009', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 209.96, 'angle': 42.25,
              'laserPower': 39,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A2_lowFreq', 'sessionLabel': 'fading_noise_45_75dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#350 trials
#45 to 75 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 12:56 pm

newSession = {'subject':subject, 'date':'20261118','session': '010', 'FOV#':1,
              'fps': 9.96, 'magnification': 2.0, 'depth': 417.08, 'angle': 42.25,
              'laserPower': 76,'wavelength': 920, 'nFrames': 7550,
              'brainArea': 'A2_lowFreq', 'sessionLabel': 'pure_tones_72dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#320 trials
#72 dB SPL
#BF mode at 4450 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=7550
#session start at 1:35 pm

newSession = {'subject':subject, 'date':'20261118','session': '011', 'FOV#':1,
              'fps': 9.96, 'magnification': 2.0, 'depth': 417.08, 'angle': 42.25,
              'laserPower': 76,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A2_lowFreq', 'sessionLabel': 'band_noise_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#350 trials
#70 dB SPL
#center freq 4450 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 2:00 pm

newSession = {'subject':subject, 'date':'20261118','session': '012', 'FOV#':1,
              'fps': 9.96, 'magnification': 2.0, 'depth': 417.08, 'angle': 42.25,
              'laserPower': 76,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A2_lowFreq', 'sessionLabel': 'noise_pair_62dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#350 trials
#62 dB SPL
#center freq 4450 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 2:12 pm

newSession = {'subject':subject, 'date':'20261118','session': '013', 'FOV#':1,
              'fps': 9.96, 'magnification': 2.0, 'depth': 417.08, 'angle': 42.25,
              'laserPower': 76,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'A2_lowFreq', 'sessionLabel': 'chord_tones_68dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#250 trials
#68 dB SPL
#F0 4450 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 2:29 pm

newSession = {'subject':subject, 'date':'20261118','session': '014', 'FOV#':1,
              'fps': 9.96, 'magnification': 2.0, 'depth': 417.08, 'angle': 42.25,
              'laserPower': 77,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A2_lowFreq', 'sessionLabel': 'fm_sounds_frange_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#350 trials
#70 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 2:38 pm

newSession = {'subject':subject, 'date':'20261118','session': '015', 'FOV#':1,
              'fps': 9.96, 'magnification': 2.0, 'depth': 417.08, 'angle': 42.25,
              'laserPower': 79,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'A2_lowFreq', 'sessionLabel': 'am_noise_68dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#250 trials
#68 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 2:51 pm

newSession = {'subject':subject, 'date':'20261118','session': '016', 'FOV#':1,
              'fps': 9.96, 'magnification': 2.0, 'depth': 417.08, 'angle': 42.25,
              'laserPower': 83,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A2_lowFreq', 'sessionLabel': 'fading_noise_45_75dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#350 trials
#45 to 75 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 3:04 pm

#added gel before searching for new FOV

newSession = {'subject':subject, 'date':'20261118','session': '017', 'FOV#':2,
              'fps': 9.96, 'magnification': 2.0, 'depth': 143.56, 'angle': 42.25,
              'laserPower': 36,'wavelength': 920, 'nFrames': 7550,
              'brainArea': 'A1_highFreq', 'sessionLabel': 'pure_tones_72dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#320 trials
#72 dB SPL
#BF mode 
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=7550
#session start at 3:31 pm

newSession = {'subject':subject, 'date':'20261208','session': '000', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 163.97, 'angle': 42.22,
              'laserPower': 35,'wavelength': 920, 'nFrames': 7550,
              'brainArea': 'A1_highFreq', 'sessionLabel': 'pure_tones_72dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#320 trials
#72 dB SPL
#BF mode at 6629 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=7550
#session start at 3:01 pm
#red channel: some cells, but many processes

newSession = {'subject':subject, 'date':'20261208','session': '001', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 163.97, 'angle': 42.25,
              'laserPower': 35,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A1_highFreq', 'sessionLabel': 'band_noise_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#350 trials
#70 dB SPL
#center freq 6629 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 3:23 pm

newSession = {'subject':subject, 'date':'20261208','session': '002', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 163.97, 'angle': 42.25,
              'laserPower': 35,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A1_highFreq', 'sessionLabel': 'noise_pair_62dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#350 trials
#62 dB SPL
#center freq 6629 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 3:38 pm

newSession = {'subject':subject, 'date':'20261208','session': '003', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 163.97, 'angle': 42.25,
              'laserPower': 35,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'A1_highFreq', 'sessionLabel': 'chord_tones_68dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#250 trials
#68 dB SPL
#F0 6629 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 3:52 pm

newSession = {'subject':subject, 'date':'20261208','session': '004', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 163.97, 'angle': 42.25,
              'laserPower': 35,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A1_highFreq', 'sessionLabel': 'fm_sounds_frange_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#350 trials
#70 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 4:02 pm

newSession = {'subject':subject, 'date':'20261208','session': '005', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 163.97, 'angle': 42.25,
              'laserPower': 35,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'A1_highFreq', 'sessionLabel': 'am_noise_68dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#250 trials
#68 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 4:16 pm

newSession = {'subject':subject, 'date':'20261208','session': '006', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 163.97, 'angle': 42.25,
              'laserPower': 35,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A1_highFreq', 'sessionLabel': 'fading_noise_45_75dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#350 trials
#45 to 75 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 4:27 pm

newSession = {'subject':subject, 'date':'20261209','session': '000', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 164.2, 'angle': 42.22,
              'laserPower': 45,'wavelength': 920, 'nFrames': 7550,
              'brainArea': 'AAF_highFreq', 'sessionLabel': 'pure_tones_72dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#320 trials
#72 dB SPL
#BF mode at 
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=7550
#session start at 10:01 am
#no reponsive cells, so moved to nearby FOV

newSession = {'subject':subject, 'date':'20261209','session': '001', 'FOV#':1,
              'fps': 9.96, 'magnification': 2.0, 'depth': 161.78, 'angle': 42.22,
              'laserPower': 35,'wavelength': 920, 'nFrames': 7550,
              'brainArea': 'AAF_highFreq', 'sessionLabel': 'pure_tones_72dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#320 trials
#72 dB SPL
#BF mode at 5429
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=7550
#session start at 10:31 am

newSession = {'subject':subject, 'date':'20261209','session': '002', 'FOV#':1,
              'fps': 9.96, 'magnification': 2.0, 'depth': 161.78, 'angle': 42.22,
              'laserPower': 35,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'AAF_highFreq', 'sessionLabel': 'band_noise_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#350 trials
#70 dB SPL
#center freq 5429 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 11:01 am

newSession = {'subject':subject, 'date':'20261209','session': '003', 'FOV#':1,
              'fps': 9.96, 'magnification': 2.0, 'depth': 161.78, 'angle': 42.22,
              'laserPower': 35,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'AAF_highFreq', 'sessionLabel': 'noise_pair_62dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#350 trials
#62 dB SPL
#center freq 5429 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 11:14 am

newSession = {'subject':subject, 'date':'20261209','session': '004', 'FOV#':1,
              'fps': 9.96, 'magnification': 2.0, 'depth': 161.78, 'angle': 42.22,
              'laserPower': 35,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'AAF_highFreq', 'sessionLabel': 'chord_tones_68dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#250 trials
#68 dB SPL
#F0 5429 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 11:29 am

newSession = {'subject':subject, 'date':'20261209','session': '005', 'FOV#':1,
              'fps': 9.96, 'magnification': 2.0, 'depth': 161.78, 'angle': 42.22,
              'laserPower': 35,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'AAF_highFreq', 'sessionLabel': 'fm_sounds_frange_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#350 trials
#70 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 11:39 am

newSession = {'subject':subject, 'date':'20261209','session': '006', 'FOV#':1,
              'fps': 9.96, 'magnification': 2.0, 'depth': 161.78, 'angle': 42.22,
              'laserPower': 35,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'AAF_highFreq', 'sessionLabel': 'am_noise_68dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#250 trials
#68 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 11:55 am

newSession = {'subject':subject, 'date':'20261209','session': '007', 'FOV#':1,
              'fps': 9.96, 'magnification': 2.0, 'depth': 161.78, 'angle': 42.22,
              'laserPower': 35,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'AAF_highFreq', 'sessionLabel': 'fading_noise_45_75dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#350 trials
#45 to 75 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 12:06 pm

newSession = {'subject':subject, 'date':'20261209','session': '008', 'FOV#':2,
              'fps': 9.96, 'magnification': 2.0, 'depth': 148.44, 'angle': 42.22,
              'laserPower': 45,'wavelength': 920, 'nFrames': 7550,
              'brainArea': 'A2_highFreq', 'sessionLabel': 'pure_tones_72dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#320 trials
#72 dB SPL
#BF mode at 
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=7550
#session start at 12:32 pm

newSession = {'subject':subject, 'date':'20261209','session': '009', 'FOV#':3,
              'fps': 9.96, 'magnification': 2.0, 'depth': 168.83, 'angle': 42.22,
              'laserPower': 35,'wavelength': 920, 'nFrames': 7550,
              'brainArea': 'A2_highFreq', 'sessionLabel': 'pure_tones_72dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#320 trials
#72 dB SPL
#BF mode at 4446 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=7550
#session start at 1:07 pm

newSession = {'subject':subject, 'date':'20261209','session': '010', 'FOV#':3,
              'fps': 9.96, 'magnification': 2.0, 'depth': 168.83, 'angle': 42.22,
              'laserPower': 35,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A2_highFreq', 'sessionLabel': 'band_noise_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#350 trials
#70 dB SPL
#center freq 4446 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 1:35 pm

newSession = {'subject':subject, 'date':'20261209','session': '011', 'FOV#':3,
              'fps': 9.96, 'magnification': 2.0, 'depth': 168.83, 'angle': 42.22,
              'laserPower': 35,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A2_highFreq', 'sessionLabel': 'noise_pair_62dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#350 trials
#62 dB SPL
#center freq 4446 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 1:48 pm

newSession = {'subject':subject, 'date':'20261209','session': '012', 'FOV#':3,
              'fps': 9.96, 'magnification': 2.0, 'depth': 168.83, 'angle': 42.22,
              'laserPower': 36,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'A2_highFreq', 'sessionLabel': 'chord_tones_68dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#250 trials
#68 dB SPL
#F0 4446 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 2:03 pm

newSession = {'subject':subject, 'date':'20261209','session': '013', 'FOV#':3,
              'fps': 9.96, 'magnification': 2.0, 'depth': 168.83, 'angle': 42.22,
              'laserPower': 36,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A2_highFreq', 'sessionLabel': 'fm_sounds_frange_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#350 trials
#70 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 2:26 pm

newSession = {'subject':subject, 'date':'20261209','session': '014', 'FOV#':3,
              'fps': 9.96, 'magnification': 2.0, 'depth': 168.83, 'angle': 42.22,
              'laserPower': 37,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'A2_highFreq', 'sessionLabel': 'am_noise_68dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#250 trials
#68 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 2:41 pm

newSession = {'subject':subject, 'date':'20261209','session': '015', 'FOV#':3,
              'fps': 9.96, 'magnification': 2.0, 'depth': 168.83, 'angle': 42.22,
              'laserPower': 37,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A2_highFreq', 'sessionLabel': 'fading_noise_45_75dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#350 trials
#45 to 75 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 2:51 pm

newSession = {'subject':subject, 'date':'20261216','session': '000', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 312, 'angle': 42.22,
              'laserPower': 79,'wavelength': 920, 'nFrames': 7550,
              'brainArea': 'A1_highFreq', 'sessionLabel': 'pure_tones_72dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#320 trials
#72 dB SPL
#BF mode at 
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=7550
#session start at 10:33 am

newSession = {'subject':subject, 'date':'20261216','session': '001', 'FOV#':1,
              'fps': 9.96, 'magnification': 2.0, 'depth': 300.56, 'angle': 42.22,
              'laserPower': 57,'wavelength': 920, 'nFrames': 7550,
              'brainArea': 'A2_highFreq', 'sessionLabel': 'pure_tones_72dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#320 trials
#72 dB SPL
#BF modes at 2982 and 5429 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=7550
#session start at 10:59 am

newSession = {'subject':subject, 'date':'20261216','session': '002', 'FOV#':1,
              'fps': 9.96, 'magnification': 2.0, 'depth': 300.56, 'angle': 42.22,
              'laserPower': 57,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A2_highFreq', 'sessionLabel': 'band_noise_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#350 trials
#70 dB SPL
#center freq 2982 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 11:34 am

newSession = {'subject':subject, 'date':'20261216','session': '003', 'FOV#':1,
              'fps': 9.96, 'magnification': 2.0, 'depth': 300.56, 'angle': 42.22,
              'laserPower': 57,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A2_highFreq', 'sessionLabel': 'noise_pair_62dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#350 trials
#62 dB SPL
#center freq 2982 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 11:47 am

newSession = {'subject':subject, 'date':'20261216','session': '004', 'FOV#':1,
              'fps': 9.96, 'magnification': 2.0, 'depth': 300.56, 'angle': 42.22,
              'laserPower': 57,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'A2_highFreq', 'sessionLabel': 'chord_tones_68dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#250 trials
#68 dB SPL
#F0 2982 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 12:02 pm

newSession = {'subject':subject, 'date':'20261216','session': '005', 'FOV#':1,
              'fps': 9.96, 'magnification': 2.0, 'depth': 300.56, 'angle': 42.22,
              'laserPower': 57,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A2_highFreq', 'sessionLabel': 'band_noise_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#350 trials
#70 dB SPL
#center freq 5429 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 12:12 pm

newSession = {'subject':subject, 'date':'20261216','session': '006', 'FOV#':1,
              'fps': 9.96, 'magnification': 2.0, 'depth': 300.56, 'angle': 42.22,
              'laserPower': 60,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A2_highFreq', 'sessionLabel': 'noise_pair_62dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#350 trials
#62 dB SPL
#center freq 5429 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 12:27 pm

newSession = {'subject':subject, 'date':'20261216','session': '007', 'FOV#':1,
              'fps': 9.96, 'magnification': 2.0, 'depth': 300.56, 'angle': 42.22,
              'laserPower': 61,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'A2_highFreq', 'sessionLabel': 'chord_tones_68dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#250 trials
#68 dB SPL
#F0 2982 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 12:41 pm

newSession = {'subject':subject, 'date':'20261216','session': '008', 'FOV#':1,
              'fps': 9.96, 'magnification': 2.0, 'depth': 300.56, 'angle': 42.22,
              'laserPower': 63,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A2_highFreq', 'sessionLabel': 'fm_sounds_frange_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#350 trials
#70 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 12:53 pm
#added gel after this session but did not move FOV at all

newSession = {'subject':subject, 'date':'20261216','session': '009', 'FOV#':1,
              'fps': 9.96, 'magnification': 2.0, 'depth': 300.56, 'angle': 42.22,
              'laserPower': 63,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'A2_highFreq', 'sessionLabel': 'am_noise_68dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#250 trials
#68 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 1:10 pm
#pyscanbox crashed at end of session after 5900 frames acquired

newSession = {'subject':subject, 'date':'20261216','session': '010', 'FOV#':1,
              'fps': 9.96, 'magnification': 2.0, 'depth': 300.56, 'angle': 42.22,
              'laserPower': 63,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A2_highFreq', 'sessionLabel': 'fading_noise_45_75dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#350 trials
#45 to 75 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 1:24 pm

newSession = {'subject':subject, 'date':'20261216','session': '011', 'FOV#':2,
              'fps': 9.96, 'magnification': 2.0, 'depth': 304.32, 'angle': 42.22,
              'laserPower': 77,'wavelength': 920, 'nFrames': 7550,
              'brainArea': 'AAF_highFreq', 'sessionLabel': 'pure_tones_72dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#320 trials
#72 dB SPL
#BF modes at 
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=7550
#session start at 1:52 pm
#aborted - no Cells!

newSession = {'subject':subject, 'date':'20261216','session': '012', 'FOV#':3,
              'fps': 9.96, 'magnification': 2.0, 'depth': 313.95, 'angle': 42.22,
              'laserPower': 75,'wavelength': 920, 'nFrames': 7550,
              'brainArea': 'AAF_highFreq', 'sessionLabel': 'pure_tones_72dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag043_20261106_140011
#320 trials
#72 dB SPL
#BF modes at 
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=7550
#session start at 2:04 pm




