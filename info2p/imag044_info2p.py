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


subject = 'imag044'
sessions = []



newSession = {'subject':subject, 'date':'20261120','session': '000', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 201.25, 'angle': 42.76,
              'laserPower': 35,'wavelength': 920, 'nFrames': 7550,
              'brainArea': 'A1_lowFreq', 'sessionLabel': 'pure_tones_72dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#320 trials
#72 dB SPL
#BF mode 3.9 kHz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=7550
#session start at 9:46 am

newSession = {'subject':subject, 'date':'20261120','session': '001', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 201.25, 'angle': 42.76,
              'laserPower': 35,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A1_lowFreq', 'sessionLabel': 'band_noise_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#70 dB SPL
#center freq 3900 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 10:15 am

newSession = {'subject':subject, 'date':'20261120','session': '002', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 201.25, 'angle': 42.76,
              'laserPower': 35,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A1_lowFreq', 'sessionLabel': 'noise_pair_62dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#62 dB SPL
#center freq 3900 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 10:30 am

newSession = {'subject':subject, 'date':'20261120','session': '003', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 201.25, 'angle': 42.76,
              'laserPower': 35,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'A1_lowFreq', 'sessionLabel': 'chord_tones_68dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#250 trials
#68 dB SPL
#F0 3900 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 10:42 am

newSession = {'subject':subject, 'date':'20261120','session': '004', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 201.25, 'angle': 42.76,
              'laserPower': 35,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A1_lowFreq', 'sessionLabel': 'fm_sounds_frange_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#70 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 10:55 am
#8 kHz center, 6 octave range

newSession = {'subject':subject, 'date':'20261120','session': '005', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 201.25, 'angle': 42.76,
              'laserPower': 35,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'A1_lowFreq', 'sessionLabel': 'am_noise_68dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#250 trials
#68 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 11:14 am

newSession = {'subject':subject, 'date':'20261120','session': '006', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 201.25, 'angle': 42.76,
              'laserPower': 35,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A1_lowFreq', 'sessionLabel': 'fading_noise_45_75dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#45 to 75 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 11:26 am

newSession = {'subject':subject, 'date':'20261124','session': '000', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 164.18, 'angle': 42.77,
              'laserPower': 30,'wavelength': 920, 'nFrames': 7550,
              'brainArea': 'AAF_lowFreq', 'sessionLabel': 'pure_tones_72dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#320 trials
#72 dB SPL
#BF mode 8 kHz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=7550
#session start at 2:22 pm

newSession = {'subject':subject, 'date':'20261124','session': '001', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 164.18, 'angle': 42.77,
              'laserPower': 30,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'AAF_lowFreq', 'sessionLabel': 'band_noise_67dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#67 dB SPL
#center freq 8000 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 2:51 pm

newSession = {'subject':subject, 'date':'20261124','session': '002', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 164.18, 'angle': 42.77,
              'laserPower': 32,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'AAF_lowFreq', 'sessionLabel': 'noise_pair_62dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#62 dB SPL
#center freq 8000 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 3:07 pm

newSession = {'subject':subject, 'date':'20261124','session': '003', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 164.18, 'angle': 42.77,
              'laserPower': 32,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'AAF_lowFreq', 'sessionLabel': 'chord_tones_68dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#250 trials
#68 dB SPL
#F0 8000 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 3:26 pm

newSession = {'subject':subject, 'date':'20261124','session': '004', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 164.18, 'angle': 42.77,
              'laserPower': 32,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'AAF_lowFreq', 'sessionLabel': 'fm_sounds_frange_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#70 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 3:36 pm
#8 kHz center, 6 octave range

newSession = {'subject':subject, 'date':'20261124','session': '005', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 164.18, 'angle': 42.77,
              'laserPower': 33,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'A1_lowFreq', 'sessionLabel': 'am_noise_68dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#250 trials
#68 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 3:51 pm

newSession = {'subject':subject, 'date':'20261124','session': '006', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 164.18, 'angle': 42.77,
              'laserPower': 34,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A1_lowFreq', 'sessionLabel': 'fading_noise_45_75dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#45 to 75 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 4:01 pm

newSession = {'subject':subject, 'date':'20261125','session': '000', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 193.61, 'angle': 42.77,
              'laserPower': 30,'wavelength': 920, 'nFrames': 7550,
              'brainArea': 'A2_lowFreq', 'sessionLabel': 'pure_tones_72dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#320 trials
#72 dB SPL
#BF modes 4446 Hz and 9884 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=7550
#session start at 10:29 am

newSession = {'subject':subject, 'date':'20261125','session': '001', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 193.61, 'angle': 42.77,
              'laserPower': 32,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A2_lowFreq', 'sessionLabel': 'band_noise_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#70 dB SPL
#center freq 8000 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#ABORTED - wrong center freq

newSession = {'subject':subject, 'date':'20261125','session': '002', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 193.61, 'angle': 42.77,
              'laserPower': 32,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A2_lowFreq', 'sessionLabel': 'band_noise_67dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#67 dB SPL
#center freq 8000 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#ABORTED - wrong dB SPL

newSession = {'subject':subject, 'date':'20261125','session': '003', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 193.61, 'angle': 42.77,
              'laserPower': 32,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A2_lowFreq', 'sessionLabel': 'band_noise_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#70 dB SPL
#center freq 4446 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 11:00 am

newSession = {'subject':subject, 'date':'20261125','session': '004', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 193.61, 'angle': 42.77,
              'laserPower': 32,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A2_lowFreq', 'sessionLabel': 'noise_pair_62dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#62 dB SPL
#center freq 4446 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#ABORTED. sound_tuning.py crashed

newSession = {'subject':subject, 'date':'20261125','session': '005', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 193.61, 'angle': 42.77,
              'laserPower': 32,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A2_lowFreq', 'sessionLabel': 'noise_pair_62dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#62 dB SPL
#center freq 4446 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 11:14 am

newSession = {'subject':subject, 'date':'20261125','session': '006', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 193.61, 'angle': 42.77,
              'laserPower': 32,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'A2_lowFreq', 'sessionLabel': 'chord_tones_68dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#250 trials
#68 dB SPL
#F0 4446 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 11:32 am

newSession = {'subject':subject, 'date':'20261125','session': '007', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 193.61, 'angle': 42.77,
              'laserPower': 32,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A2_lowFreq', 'sessionLabel': 'band_noise_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#70 dB SPL
#center freq 9884 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 11:42 am

newSession = {'subject':subject, 'date':'20261125','session': '008', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 193.61, 'angle': 42.77,
              'laserPower': 32,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A2_lowFreq', 'sessionLabel': 'noise_pair_62dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#62 dB SPL
#center freq 9884 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 11:56 am

newSession = {'subject':subject, 'date':'20261125','session': '009', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 193.61, 'angle': 42.77,
              'laserPower': 32,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'A2_lowFreq', 'sessionLabel': 'chord_tones_68dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#250 trials
#68 dB SPL
#F0 8000 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 12:18 pm

newSession = {'subject':subject, 'date':'20261125','session': '010', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 193.61, 'angle': 42.77,
              'laserPower': 33,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A2_lowFreq', 'sessionLabel': 'fm_sounds_frange_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#70 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 12:28 pm

newSession = {'subject':subject, 'date':'20261125','session': '011', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 193.61, 'angle': 42.77,
              'laserPower': 34,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'A2_lowFreq', 'sessionLabel': 'am_noise_68dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#250 trials
#68 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 12:42 pm

newSession = {'subject':subject, 'date':'20261125','session': '012', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 193.61, 'angle': 42.77,
              'laserPower': 34,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A2_lowFreq', 'sessionLabel': 'fading_noise_45_75dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#45 to 75 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 12:53 pm

newSession = {'subject':subject, 'date':'20261125','session': '013', 'FOV#':1,
              'fps': 9.96, 'magnification': 2.0, 'depth': 401.23, 'angle': 42.77,
              'laserPower': 85,'wavelength': 920, 'nFrames': 7550,
              'brainArea': 'A2_lowFreq', 'sessionLabel': 'pure_tones_72dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#320 trials
#72 dB SPL
#BF modes 
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=7550
#session start at 1:10 pm
#only 6 cells detected in BF quick check, so moved superficial for FOV2

newSession = {'subject':subject, 'date':'20261125','session': '014', 'FOV#':2,
              'fps': 9.96, 'magnification': 2.0, 'depth': 335.04, 'angle': 42.77,
              'laserPower': 71,'wavelength': 920, 'nFrames': 7550,
              'brainArea': 'A2_lowFreq', 'sessionLabel': 'pure_tones_72dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#320 trials
#72 dB SPL
#BF mode 8 kHz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=7550
#session start at 1:34 pm

newSession = {'subject':subject, 'date':'20261125','session': '015', 'FOV#':2,
              'fps': 9.96, 'magnification': 2.0, 'depth': 335.04, 'angle': 42.77,
              'laserPower': 75,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A2_lowFreq', 'sessionLabel': 'band_noise_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#70 dB SPL
#center freq 8000 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 2:13 pm

newSession = {'subject':subject, 'date':'20261125','session': '016', 'FOV#':2,
              'fps': 9.96, 'magnification': 2.0, 'depth': 335.04, 'angle': 42.77,
              'laserPower': 75,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A2_lowFreq', 'sessionLabel': 'noise_pair_62dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#62 dB SPL
#center freq 8000 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 2:29 pm

newSession = {'subject':subject, 'date':'20261125','session': '017', 'FOV#':2,
              'fps': 9.96, 'magnification': 2.0, 'depth': 335.04, 'angle': 42.77,
              'laserPower': 75,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'A2_lowFreq', 'sessionLabel': 'chord_tones_68dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#250 trials
#68 dB SPL
#F0 8000 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 2:45 pm

newSession = {'subject':subject, 'date':'20261125','session': '018', 'FOV#':2,
              'fps': 9.96, 'magnification': 2.0, 'depth': 335.04, 'angle': 42.77,
              'laserPower': 75,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A2_lowFreq', 'sessionLabel': 'fm_sounds_frange_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#70 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 12:28 pm

newSession = {'subject':subject, 'date':'20261125','session': '019', 'FOV#':2,
              'fps': 9.96, 'magnification': 2.0, 'depth': 335.04, 'angle': 42.77,
              'laserPower': 75,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'A2_lowFreq', 'sessionLabel': 'am_noise_68dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#250 trials
#68 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 12:42 pm

newSession = {'subject':subject, 'date':'20261125','session': '020', 'FOV#':2,
              'fps': 9.96, 'magnification': 2.0, 'depth': 335.04, 'angle': 42.77,
              'laserPower': 75,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A2_lowFreq', 'sessionLabel': 'fading_noise_45_75dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#45 to 75 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 12:53 pm

newSession = {'subject':subject, 'date':'20261201','session': '000', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 346.81, 'angle': 42.78,
              'laserPower': 70,'wavelength': 920, 'nFrames': 7550,
              'brainArea': 'A1_lowFreq', 'sessionLabel': 'pure_tones_72dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#320 trials
#72 dB SPL
#BF modes 3.6 and 14.7 kHz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=7550
#session start at 10:15 am

newSession = {'subject':subject, 'date':'20261201','session': '001', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 346.81, 'angle': 42.78,
              'laserPower': 70,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A1_lowFreq', 'sessionLabel': 'band_noise_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#70 dB SPL
#center freq 3600 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 10:41 am

newSession = {'subject':subject, 'date':'20261201','session': '002', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 346.81, 'angle': 42.78,
              'laserPower': 70,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A1_lowFreq', 'sessionLabel': 'noise_pair_62dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#62 dB SPL
#center freq 3600 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 10:55 am

newSession = {'subject':subject, 'date':'20261201','session': '003', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 346.81, 'angle': 42.78,
              'laserPower': 70,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'A1_lowFreq', 'sessionLabel': 'chord_tones_68dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#250 trials
#68 dB SPL
#F0 3600 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 11:16 am

newSession = {'subject':subject, 'date':'20261201','session': '004', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 346.81, 'angle': 42.78,
              'laserPower': 70,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A1_lowFreq', 'sessionLabel': 'band_noise_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#70 dB SPL
#center freq 14700 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 11:26 am
#ABORTED - sound_tuning.py restarted when sound server crashed. restarted sound server.

newSession = {'subject':subject, 'date':'20261201','session': '005', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 346.81, 'angle': 42.78,
              'laserPower': 70,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A1_lowFreq', 'sessionLabel': 'band_noise_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#70 dB SPL
#center freq 14700 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 11:28 am
#use this band noise for 14.7 kHz, not session 004 (aborted)

newSession = {'subject':subject, 'date':'20261201','session': '006', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 346.81, 'angle': 42.78,
              'laserPower': 70,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A1_lowFreq', 'sessionLabel': 'noise_pair_62dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#62 dB SPL
#center freq 14700 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 11:56 am

newSession = {'subject':subject, 'date':'20261201','session': '007', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 346.81, 'angle': 42.78,
              'laserPower': 70,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'A1_lowFreq', 'sessionLabel': 'chord_tones_68dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#250 trials
#68 dB SPL
#F0 7350 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 12:13 pm
#note that intended F0 was 3675 Hz, so that 3rd tone would be near BF mode, but didn't think it through correctly.

newSession = {'subject':subject, 'date':'20261201','session': '008', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 346.81, 'angle': 42.78,
              'laserPower': 73,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A1_lowFreq', 'sessionLabel': 'fm_sounds_frange_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#70 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 12:24 pm

newSession = {'subject':subject, 'date':'20261201','session': '009', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 346.81, 'angle': 42.78,
              'laserPower': 74,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'A1_lowFreq', 'sessionLabel': 'am_noise_68dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#250 trials
#68 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 12:38 pm

newSession = {'subject':subject, 'date':'20261201','session': '010', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 346.81, 'angle': 42.78,
              'laserPower': 76,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A1_lowFreq', 'sessionLabel': 'fading_noise_45_75dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#45 to 75 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 12:49 pm

newSession = {'subject':subject, 'date':'20261201','session': '011', 'FOV#':1,
              'fps': 9.96, 'magnification': 2.0, 'depth': 358.53, 'angle': 42.78,
              'laserPower': 75,'wavelength': 920, 'nFrames': 7550,
              'brainArea': 'AAF_lowFreq', 'sessionLabel': 'pure_tones_72dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#320 trials
#72 dB SPL
#BF mode 9884 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=7550
#session start at 1:15 pm

newSession = {'subject':subject, 'date':'20261201','session': '012', 'FOV#':1,
              'fps': 9.96, 'magnification': 2.0, 'depth': 358.53, 'angle': 42.78,
              'laserPower': 75,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'AAF_lowFreq', 'sessionLabel': 'band_noise_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#70 dB SPL
#center freq 9884 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 1:59 pm

newSession = {'subject':subject, 'date':'20261201','session': '013', 'FOV#':1,
              'fps': 9.96, 'magnification': 2.0, 'depth': 358.53, 'angle': 42.78,
              'laserPower': 75,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'AAF_lowFreq', 'sessionLabel': 'noise_pair_62dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#62 dB SPL
#center freq 9884 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 2:17 pm

newSession = {'subject':subject, 'date':'20261201','session': '014', 'FOV#':1,
              'fps': 9.96, 'magnification': 2.0, 'depth': 358.53, 'angle': 42.78,
              'laserPower': 77,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'AAF_lowFreq', 'sessionLabel': 'chord_tones_68dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#250 trials
#68 dB SPL
#F0 8000 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 2:32 pm

newSession = {'subject':subject, 'date':'20261201','session': '015', 'FOV#':1,
              'fps': 9.96, 'magnification': 2.0, 'depth': 358.53, 'angle': 42.78,
              'laserPower': 77,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'AAF_lowFreq', 'sessionLabel': 'fm_sounds_frange_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#70 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 2:43 pm

newSession = {'subject':subject, 'date':'20261201','session': '016', 'FOV#':1,
              'fps': 9.96, 'magnification': 2.0, 'depth': 358.53, 'angle': 42.78,
              'laserPower': 77,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'AAF_lowFreq', 'sessionLabel': 'am_noise_68dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#250 trials
#68 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 3:09 pm

newSession = {'subject':subject, 'date':'20261201','session': '017', 'FOV#':1,
              'fps': 9.96, 'magnification': 2.0, 'depth': 358.53, 'angle': 42.78,
              'laserPower': 81,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'AAF_lowFreq', 'sessionLabel': 'fading_noise_45_75dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#45 to 75 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 3:19 pm

newSession = {'subject':subject, 'date':'20261201','session': '018', 'FOV#':2,
              'fps': 9.96, 'magnification': 2.0, 'depth': 135.46, 'angle': 42.78,
              'laserPower': 37,'wavelength': 920, 'nFrames': 7550,
              'brainArea': 'AAF_highFreq', 'sessionLabel': 'pure_tones_72dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#320 trials
#72 dB SPL
#BF mode 9884 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=7550
#session start at 3:39 pm

newSession = {'subject':subject, 'date':'20261201','session': '019', 'FOV#':2,
              'fps': 9.96, 'magnification': 2.0, 'depth': 135.46, 'angle': 42.78,
              'laserPower': 37,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'AAF_highFreq', 'sessionLabel': 'band_noise_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#70 dB SPL
#center freq 9884 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 4:07 pm

newSession = {'subject':subject, 'date':'20261201','session': '020', 'FOV#':2,
              'fps': 9.96, 'magnification': 2.0, 'depth': 135.46, 'angle': 42.78,
              'laserPower': 37,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'AAF_highFreq', 'sessionLabel': 'noise_pair_62dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#62 dB SPL
#center freq 9884 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 4:21 pm

newSession = {'subject':subject, 'date':'20261201','session': '021', 'FOV#':2,
              'fps': 9.96, 'magnification': 2.0, 'depth': 135.46, 'angle': 42.78,
              'laserPower': 37,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'AAF_highFreq', 'sessionLabel': 'chord_tones_68dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#250 trials
#68 dB SPL
#F0 9884 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 4:36 pm

newSession = {'subject':subject, 'date':'20261202','session': '000', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 175.13, 'angle': 42.78,
              'laserPower': 30,'wavelength': 920, 'nFrames': 7550,
              'brainArea': 'A1_highFreq', 'sessionLabel': 'pure_tones_72dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#320 trials
#72 dB SPL
#BF modes 3.641 and 14.7 kHz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=7550
#session start at 9:59 am

newSession = {'subject':subject, 'date':'20261202','session': '001', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 175.13, 'angle': 42.78,
              'laserPower': 30,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A1_highFreq', 'sessionLabel': 'band_noise_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#70 dB SPL
#center freq 3641 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 10:30 am

newSession = {'subject':subject, 'date':'20261202','session': '002', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 175.13, 'angle': 42.78,
              'laserPower': 30,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A1_highFreq', 'sessionLabel': 'noise_pair_62dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#62 dB SPL
#center freq 3641 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 10:47 am

newSession = {'subject':subject, 'date':'20261202','session': '003', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 175.13, 'angle': 42.78,
              'laserPower': 30,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'A1_highFreq', 'sessionLabel': 'chord_tones_68dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#250 trials
#68 dB SPL
#F0 3641 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 11:03 am
#exited sound_tuning.py before 2p imaging finished, which may impede analysis. RERUN!

newSession = {'subject':subject, 'date':'20261202','session': '004', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 175.13, 'angle': 42.78,
              'laserPower': 30,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'A1_highFreq', 'sessionLabel': 'chord_tones_68dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#250 trials
#68 dB SPL
#F0 3641 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 11:12 am
#redo of session 003, in case analysis of 003 fails due to extra artifactual behavioral events at end

newSession = {'subject':subject, 'date':'20261202','session': '005', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 175.13, 'angle': 42.78,
              'laserPower': 30,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A1_highFreq', 'sessionLabel': 'band_noise_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#70 dB SPL
#center freq 14700 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 11:27 am

newSession = {'subject':subject, 'date':'20261202','session': '006', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 175.13, 'angle': 42.78,
              'laserPower': 30,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A1_highFreq', 'sessionLabel': 'noise_pair_62dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#62 dB SPL
#center freq 14700 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 11:47 am

newSession = {'subject':subject, 'date':'20261202','session': '007', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 175.13, 'angle': 42.78,
              'laserPower': 30,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A1_highFreq', 'sessionLabel': 'fm_sounds_frange_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#70 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 11:56 am

newSession = {'subject':subject, 'date':'20261202','session': '008', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 175.13, 'angle': 42.78,
              'laserPower': 30,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'A1_highFreq', 'sessionLabel': 'am_noise_68dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#250 trials
#68 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 12:10 pm

newSession = {'subject':subject, 'date':'20261202','session': '009', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 175.13, 'angle': 42.78,
              'laserPower': 30,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A1_highFreq', 'sessionLabel': 'fading_noise_45_75dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#45 to 75 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 12:20 pm

newSession = {'subject':subject, 'date':'20261202','session': '010', 'FOV#':1,
              'fps': 9.96, 'magnification': 2.0, 'depth': 411.57, 'angle': 42.78,
              'laserPower': 76,'wavelength': 920, 'nFrames': 7550,
              'brainArea': 'A1_highFreq', 'sessionLabel': 'pure_tones_72dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#320 trials
#72 dB SPL
#BF modes 
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=7550
#session start at 12:37 pm
#Moved directly down from FOV0 to FOV1 with no x or y movement
#too few cells, so moved down to FOV2 for session 011

newSession = {'subject':subject, 'date':'20261202','session': '011', 'FOV#':2,
              'fps': 9.96, 'magnification': 2.0, 'depth': 371.65, 'angle': 42.78,
              'laserPower': 78,'wavelength': 920, 'nFrames': 7550,
              'brainArea': 'A1_highFreq', 'sessionLabel': 'pure_tones_72dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#320 trials
#72 dB SPL
#BF modes 
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=7550
#session start at 1:04 pm
#few cells, so moved down to FOV3 for session 012

newSession = {'subject':subject, 'date':'20261202','session': '012', 'FOV#':3,
              'fps': 9.96, 'magnification': 2.0, 'depth': 148.16, 'angle': 42.78,
              'laserPower': 31,'wavelength': 920, 'nFrames': 7550,
              'brainArea': 'AAF_highFreq', 'sessionLabel': 'pure_tones_72dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#320 trials
#72 dB SPL
#BF mode 9884 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=7550
#session start at 1:45 pm

newSession = {'subject':subject, 'date':'20261202','session': '013', 'FOV#':3,
              'fps': 9.96, 'magnification': 2.0, 'depth': 148.16, 'angle': 42.78,
              'laserPower': 31,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'AAF_highFreq', 'sessionLabel': 'band_noise_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#70 dB SPL
#center freq 9884 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 2:17 pm

newSession = {'subject':subject, 'date':'20261202','session': '014', 'FOV#':3,
              'fps': 9.96, 'magnification': 2.0, 'depth': 148.16, 'angle': 42.78,
              'laserPower': 32,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'AAF_highFreq', 'sessionLabel': 'noise_pair_62dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#62 dB SPL
#center freq 9884 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 2:44 pm

newSession = {'subject':subject, 'date':'20261202','session': '015', 'FOV#':3,
              'fps': 9.96, 'magnification': 2.0, 'depth': 148.16, 'angle': 42.78,
              'laserPower': 32,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'AAF_highFreq', 'sessionLabel': 'chord_tones_68dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#250 trials
#68 dB SPL
#F0 9884 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 2:58 pm

newSession = {'subject':subject, 'date':'20261202','session': '016', 'FOV#':3,
              'fps': 9.96, 'magnification': 2.0, 'depth': 148.16, 'angle': 42.78,
              'laserPower': 32,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'AAF_highFreq', 'sessionLabel': 'fm_sounds_frange_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#70 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 3:09 pm

newSession = {'subject':subject, 'date':'20261202','session': '017', 'FOV#':3,
              'fps': 9.96, 'magnification': 2.0, 'depth': 148.16, 'angle': 42.78,
              'laserPower': 32,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'AAF_highFreq', 'sessionLabel': 'am_noise_68dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#250 trials
#68 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 3:23 pm

newSession = {'subject':subject, 'date':'20261202','session': '018', 'FOV#':3,
              'fps': 9.96, 'magnification': 2.0, 'depth': 148.16, 'angle': 42.78,
              'laserPower': 32,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'AAF_highFreq', 'sessionLabel': 'fading_noise_45_75dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#45 to 75 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 3:34 pm

newSession = {'subject':subject, 'date':'20261202','session': '019', 'FOV#':4,
              'fps': 9.96, 'magnification': 2.0, 'depth': 355.66, 'angle': 42.78,
              'laserPower': 75,'wavelength': 920, 'nFrames': 7550,
              'brainArea': 'AAF_highFreq', 'sessionLabel': 'pure_tones_72dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#320 trials
#72 dB SPL
#BF mode 4446 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=7550
#session start at 3:51 pm

newSession = {'subject':subject, 'date':'20261202','session': '020', 'FOV#':4,
              'fps': 9.96, 'magnification': 2.0, 'depth': 355.66, 'angle': 42.78,
              'laserPower': 77,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'AAF_highFreq', 'sessionLabel': 'band_noise_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#70 dB SPL
#center freq 4446 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 4:17 pm

newSession = {'subject':subject, 'date':'20261202','session': '021', 'FOV#':4,
              'fps': 9.96, 'magnification': 2.0, 'depth': 355.66, 'angle': 42.78,
              'laserPower': 79,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'AAF_highFreq', 'sessionLabel': 'noise_pair_62dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#62 dB SPL
#center freq 4446 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 4:31 pm

newSession = {'subject':subject, 'date':'20261202','session': '022', 'FOV#':4,
              'fps': 9.96, 'magnification': 2.0, 'depth': 355.66, 'angle': 42.78,
              'laserPower': 79,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'AAF_highFreq', 'sessionLabel': 'chord_tones_68dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#250 trials
#68 dB SPL
#F0 4446 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 4:45 pm

newSession = {'subject':subject, 'date':'20261203','session': '000', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 138.98, 'angle': 42.78,
              'laserPower': 34,'wavelength': 920, 'nFrames': 7550,
              'brainArea': 'A2_highFreq', 'sessionLabel': 'pure_tones_72dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#320 trials
#72 dB SPL
#BF mode 9884 Hz 
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=7550
#session start at 10:49 am

newSession = {'subject':subject, 'date':'20261203','session': '001', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 138.98, 'angle': 42.78,
              'laserPower': 34,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A2_highFreq', 'sessionLabel': 'band_noise_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#70 dB SPL
#center freq 9884 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 11:29 am

newSession = {'subject':subject, 'date':'20261203','session': '002', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 138.98, 'angle': 42.78,
              'laserPower': 34,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A2_highFreq', 'sessionLabel': 'noise_pair_62dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#62 dB SPL
#center freq 9884 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 11:43 am

newSession = {'subject':subject, 'date':'20261203','session': '003', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 138.98, 'angle': 42.78,
              'laserPower': 34,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'A2_highFreq', 'sessionLabel': 'chord_tones_68dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#250 trials
#68 dB SPL
#F0 9884 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 11:59 am

newSession = {'subject':subject, 'date':'20261203','session': '004', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 138.98, 'angle': 42.78,
              'laserPower': 34,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A2_highFreq', 'sessionLabel': 'fm_sounds_frange_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#70 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 12:09 pm

newSession = {'subject':subject, 'date':'20261203','session': '005', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 138.98, 'angle': 42.78,
              'laserPower': 34,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'A2_highFreq', 'sessionLabel': 'am_noise_68dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#250 trials
#68 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 12:24 pm

newSession = {'subject':subject, 'date':'20261203','session': '006', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 138.98, 'angle': 42.78,
              'laserPower': 34,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A2_highFreq', 'sessionLabel': 'fading_noise_45_75dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#45 to 75 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 12:34 pm

newSession = {'subject':subject, 'date':'20261203','session': '007', 'FOV#':1,
              'fps': 9.96, 'magnification': 2.0, 'depth': 374.33, 'angle': 42.78,
              'laserPower': 80,'wavelength': 920, 'nFrames': 7550,
              'brainArea': 'A2_highFreq', 'sessionLabel': 'pure_tones_72dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#320 trials
#72 dB SPL
#BF mode 
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=7550
#session start at 12:52 pm

newSession = {'subject':subject, 'date':'20261203','session': '008', 'FOV#':2,
              'fps': 9.96, 'magnification': 2.0, 'depth': 337.64, 'angle': 42.78,
              'laserPower': 75,'wavelength': 920, 'nFrames': 7550,
              'brainArea': 'A2_highFreq', 'sessionLabel': 'pure_tones_72dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#320 trials
#72 dB SPL
#BF modes 14736 and 9884 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=7550
#session start at 1:21 pm

newSession = {'subject':subject, 'date':'20261203','session': '009', 'FOV#':2,
              'fps': 9.96, 'magnification': 2.0, 'depth': 337.64, 'angle': 42.78,
              'laserPower': 80,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A2_highFreq', 'sessionLabel': 'band_noise_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#70 dB SPL
#center freq 14736 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 1:48 pm

newSession = {'subject':subject, 'date':'20261203','session': '010', 'FOV#':2,
              'fps': 9.96, 'magnification': 2.0, 'depth': 337.64, 'angle': 42.78,
              'laserPower': 80,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A2_highFreq', 'sessionLabel': 'noise_pair_62dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#62 dB SPL
#center freq 14736 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 2:03 pm

newSession = {'subject':subject, 'date':'20261203','session': '011', 'FOV#':2,
              'fps': 9.96, 'magnification': 2.0, 'depth': 337.64, 'angle': 42.78,
              'laserPower': 80,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'A2_highFreq', 'sessionLabel': 'chord_tones_68dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#250 trials
#68 dB SPL
#F0 9884 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 2:19 pm

newSession = {'subject':subject, 'date':'20261203','session': '012', 'FOV#':2,
              'fps': 9.96, 'magnification': 2.0, 'depth': 337.64, 'angle': 42.78,
              'laserPower': 80,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A2_highFreq', 'sessionLabel': 'fm_sounds_frange_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#70 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 2:28 pm

newSession = {'subject':subject, 'date':'20261203','session': '013', 'FOV#':2,
              'fps': 9.96, 'magnification': 2.0, 'depth': 337.64, 'angle': 42.78,
              'laserPower': 80,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'A2_highFreq', 'sessionLabel': 'am_noise_68dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#250 trials
#68 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 2:42 pm

newSession = {'subject':subject, 'date':'20261203','session': '014', 'FOV#':2,
              'fps': 9.96, 'magnification': 2.0, 'depth': 337.64, 'angle': 42.78,
              'laserPower': 80,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A2_highFreq', 'sessionLabel': 'fading_noise_45_75dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#45 to 75 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 2:54 pm

newSession = {'subject':subject, 'date':'20261208','session': '000', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 338.02, 'angle': 42.78,
              'laserPower': 75,'wavelength': 920, 'nFrames': 7550,
              'brainArea': 'A1_highFreq', 'sessionLabel': 'pure_tones_72dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#320 trials
#72 dB SPL
#BF modes 4446 and 14736 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=7550
#session start at 10:01 am

newSession = {'subject':subject, 'date':'20261208','session': '001', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 338.02, 'angle': 42.78,
              'laserPower': 76,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A1_highFreq', 'sessionLabel': 'band_noise_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#70 dB SPL
#center freq 14736 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 10:27 am

newSession = {'subject':subject, 'date':'20261208','session': '002', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 338.02, 'angle': 42.78,
              'laserPower': 76,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A1_highFreq', 'sessionLabel': 'noise_pair_62dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#62 dB SPL
#center freq 14736 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 10:41 am

newSession = {'subject':subject, 'date':'20261208','session': '003', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 338.02, 'angle': 42.78,
              'laserPower': 76,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A1_highFreq', 'sessionLabel': 'band_noise_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#70 dB SPL
#center freq 4446 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 10:56 am

newSession = {'subject':subject, 'date':'20261208','session': '004', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 338.02, 'angle': 42.78,
              'laserPower': 76,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A1_highFreq', 'sessionLabel': 'noise_pair_62dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#62 dB SPL
#center freq 4446 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 11:10 am

newSession = {'subject':subject, 'date':'20261208','session': '005', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 338.02, 'angle': 42.78,
              'laserPower': 76,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'A1_highFreq', 'sessionLabel': 'chord_tones_68dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#250 trials
#68 dB SPL
#F0 4446 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 11:26 am

newSession = {'subject':subject, 'date':'20261208','session': '006', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 338.02, 'angle': 42.78,
              'laserPower': 76,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A1_highFreq', 'sessionLabel': 'fm_sounds_frange_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#70 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 11:35 am

newSession = {'subject':subject, 'date':'20261208','session': '007', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 338.02, 'angle': 42.78,
              'laserPower': 76,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'A1_highFreq', 'sessionLabel': 'am_noise_68dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#250 trials
#68 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 11:51 am

newSession = {'subject':subject, 'date':'20261208','session': '008', 'FOV#':0,
              'fps': 9.96, 'magnification': 2.0, 'depth': 338.02, 'angle': 42.78,
              'laserPower': 77,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'A1_highFreq', 'sessionLabel': 'fading_noise_45_75dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#45 to 75 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 12:01 pm

newSession = {'subject':subject, 'date':'20261208','session': '009', 'FOV#':1,
              'fps': 9.96, 'magnification': 2.0, 'depth': 376.62, 'angle': 42.78,
              'laserPower': 76,'wavelength': 920, 'nFrames': 7550,
              'brainArea': 'AAF_highFreq', 'sessionLabel': 'pure_tones_72dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#320 trials
#72 dB SPL
#BF mode 9884 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=7550
#session start at 12:28 pm

newSession = {'subject':subject, 'date':'20261208','session': '010', 'FOV#':1,
              'fps': 9.96, 'magnification': 2.0, 'depth': 376.62, 'angle': 42.78,
              'laserPower': 76,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'AAF_highFreq', 'sessionLabel': 'band_noise_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#70 dB SPL
#center freq 9884 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 12:56 pm

newSession = {'subject':subject, 'date':'20261208','session': '011', 'FOV#':1,
              'fps': 9.96, 'magnification': 2.0, 'depth': 376.62, 'angle': 42.78,
              'laserPower': 76,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'AAF_highFreq', 'sessionLabel': 'noise_pair_62dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#62 dB SPL
#center freq 9884 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 1:08 pm

newSession = {'subject':subject, 'date':'20261208','session': '012', 'FOV#':1,
              'fps': 9.96, 'magnification': 2.0, 'depth': 376.62, 'angle': 42.78,
              'laserPower': 76,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'AAF_highFreq', 'sessionLabel': 'chord_tones_68dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#250 trials
#68 dB SPL
#F0 9884 Hz
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 1:24 pm

newSession = {'subject':subject, 'date':'20261208','session': '013', 'FOV#':1,
              'fps': 9.96, 'magnification': 2.0, 'depth': 376.62, 'angle': 42.78,
              'laserPower': 76,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'AAF_highFreq', 'sessionLabel': 'fm_sounds_frange_70dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#70 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 1:36 pm

newSession = {'subject':subject, 'date':'20261208','session': '014', 'FOV#':1,
              'fps': 9.96, 'magnification': 2.0, 'depth': 376.62, 'angle': 42.78,
              'laserPower': 76,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'AAF_highFreq', 'sessionLabel': 'am_noise_68dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#250 trials
#68 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 1:48 pm
#ABORTED - sound_tuning.py / sound server crashed

newSession = {'subject':subject, 'date':'20261208','session': '015', 'FOV#':1,
              'fps': 9.96, 'magnification': 2.0, 'depth': 376.62, 'angle': 42.78,
              'laserPower': 77,'wavelength': 920, 'nFrames': 5900,
              'brainArea': 'AAF_highFreq', 'sessionLabel': 'am_noise_68dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#250 trials
#68 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=5900
#session start at 1:52 pm

newSession = {'subject':subject, 'date':'20261208','session': '016', 'FOV#':1,
              'fps': 9.96, 'magnification': 2.0, 'depth': 376.62, 'angle': 42.78,
              'laserPower': 77,'wavelength': 920, 'nFrames': 8260,
              'brainArea': 'AAF_highFreq', 'sessionLabel': 'fading_noise_45_75dB',
              'pmt': [0,1], 'paradigm':'sound_tuning'}
sessions.append(newSession)
#WF_map imag044_20261110_130331
#350 trials
#45 to 75 dB SPL
#total frames = scan rate * #trials * (stim_dur + isi_mean)*1.128=8260
#session start at 2:02 pm

