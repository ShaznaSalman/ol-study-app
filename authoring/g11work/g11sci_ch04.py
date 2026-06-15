# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_paper import build
from mcqkit import Bank

b = Bank(404)
b.group("Mechanical Waves")
b.m("Waves that need a material medium to travel are called,", "mechanical waves", "electromagnetic waves", "radio waves", "light waves")
b.m("A slinky is,", "a coil made of steel wire", "a stretched rubber band", "a metal rod", "a tuning fork")
b.m("Which of the following is NOT a mechanical wave?", "light", "a water wave", "a sound wave", "a wave on a guitar string")
b.m("For a mechanical wave to propagate, the particles of the medium,", "must take part in the motion", "must travel with the wave to the end", "must be absent", "must be electrically charged")
b.m("Mechanical waves are divided into two types according to the direction of particle motion. They are,", "transverse and longitudinal", "radio and micro", "infrared and ultraviolet", "compression and rarefaction")
b.group("Transverse Waves")
b.m("In a transverse wave the particles of the medium move,", "perpendicular to the direction of the wave", "parallel to the direction of the wave", "in circles only", "with the wave to the end of the medium")
b.m("When a slinky on a table is shaken left and right, the ribbons tied to it move,", "perpendicular to the direction the wave travels", "along the direction the wave travels", "not at all", "in the direction of the fixed end only")
b.m("A ball floating on a pond moves up and down when ripples pass. This shows that water waves are,", "transverse", "longitudinal", "electromagnetic", "stationary")
b.m("Points on a wave where particles have the maximum upward displacement are called,", "crests", "troughs", "compressions", "rarefactions")
b.m("Points on a wave where particles have the maximum downward displacement are called,", "troughs", "crests", "rarefactions", "nodes")
b.m("A wave on a string with one end tied to a post and the other shaken up and down is,", "a transverse wave", "a longitudinal wave", "a sound wave", "an electromagnetic wave")
b.group("Longitudinal Waves")
b.m("In a longitudinal wave the particles of the medium vibrate,", "parallel to the direction of the wave", "perpendicular to the direction of the wave", "in circles", "only upward")
b.m("When the free end of a slinky is pushed forward, the coils bunch up. This region is a,", "compression", "rarefaction", "crest", "trough")
b.m("When the free end of a slinky is pulled back, the coils spread out. This region is a,", "rarefaction", "compression", "crest", "amplitude")
b.m("Sound waves in air are,", "longitudinal waves", "transverse waves", "electromagnetic waves", "surface waves only")
b.m("Longitudinal waves can travel through,", "solids, liquids and gases", "solids only", "a vacuum only", "liquid surfaces only")
b.m("Transverse mechanical waves mainly travel,", "along the surfaces of solids and liquids or along strings", "through gases only", "through a vacuum", "only inside the earth")
b.m("When you touch a sounding tuning fork with your finger, you feel,", "vibrations of its arms", "heat", "an electric shock", "nothing")
b.group("Quantities of Wave Motion")
b.m("The maximum displacement of a particle from its central position in a wave is the,", "amplitude", "wavelength", "frequency", "period")
b.m("The distance between two consecutive crests is the,", "wavelength", "amplitude", "period", "frequency")
b.m("The symbol used for wavelength is,", "λ (lambda)", "f", "T", "v")
b.m("The time taken by a particle to make one complete oscillation is the,", "period", "frequency", "wavelength", "amplitude")
b.m("The number of oscillations made by a particle in one second is the,", "frequency", "period", "amplitude", "speed")
b.m("The unit of frequency is the,", "hertz (Hz)", "metre (m)", "second (s)", "newton (N)")
b.m("Frequency and period are related by,", "f = 1/T", "f = T", "f = T/2", "f = 2T")
b.m("The speed of a wave is given by,", "v = f λ", "v = f / λ", "v = λ / f", "v = f + λ")
b.m("A wave has a period of 0.02 s. Its frequency is,", "50 Hz", "20 Hz", "0.02 Hz", "200 Hz")
b.m("A wave has frequency 50 Hz and wavelength 2 m. Its speed is,", "100 m s^{-1}", "25 m s^{-1}", "52 m s^{-1}", "0.04 m s^{-1}")
b.m("A sound of frequency 330 Hz travels at 330 m s^{-1}. Its wavelength is,", "1 m", "330 m", "0.5 m", "660 m")
b.m("A metal blade makes 50 vibrations in 5 s. Its frequency is,", "10 Hz", "250 Hz", "0.1 Hz", "55 Hz")
b.m("A slow back-and-forth motion is called an oscillation; a fast one is called a,", "vibration", "rarefaction", "wavelength", "crest")
b.m("The distance between two consecutive compressions of a sound wave is equal to the,", "wavelength", "amplitude", "period", "frequency")
b.m("The time taken by a wave to travel one wavelength is equal to the,", "period", "frequency", "amplitude", "speed")
b.group("Electromagnetic Waves")
b.m("Electromagnetic waves,", "do not need a material medium", "need air to travel", "are longitudinal", "travel only through solids")
b.m("In an electromagnetic wave, the electric and magnetic fields are,", "perpendicular to each other and to the direction of the wave", "parallel to each other", "parallel to the direction of the wave", "absent in a vacuum")
b.m("Electromagnetic waves belong to the class of,", "transverse waves", "longitudinal waves", "mechanical waves", "sound waves")
b.m("The speed of electromagnetic waves in a vacuum, used in calculations, is,", "3 x 10^{8} m s^{-1}", "330 m s^{-1}", "1400 m s^{-1}", "3 x 10^{5} m s^{-1}")
b.m("The speed of electromagnetic waves in a material medium compared with a vacuum is,", "less", "greater", "the same", "zero")
b.m("Electromagnetic waves are,", "not affected by external electric or magnetic fields", "bent by magnets", "stopped by electric fields", "only produced by the sun")
b.m("A radio station broadcasts at 3 x 10^{6} Hz. The wavelength of its waves is,", "100 m", "10 m", "1000 m", "9 x 10^{14} m")
b.m("The equation c = f λ is used for,", "electromagnetic waves", "sound waves only", "water waves only", "longitudinal waves only")
b.group("Electromagnetic Spectrum")
b.m("Which electromagnetic waves have the highest frequency?", "gamma rays", "radio waves", "microwaves", "infrared rays")
b.m("Which electromagnetic waves have the longest wavelength?", "radio waves", "gamma rays", "X-rays", "ultraviolet rays")
b.m("Arranged from low to high frequency, which order is correct?", "radio, microwave, infrared, visible", "visible, infrared, microwave, radio", "gamma, X-ray, radio, visible", "infrared, radio, visible, microwave")
b.m("The narrow band of the spectrum that our eyes can detect is,", "visible light", "infrared", "ultraviolet", "microwaves")
b.m("The wavelength range of visible light is about,", "400 nm to 690 nm", "1 m to 10 m", "1 mm to 1 cm", "0.01 nm to 1 nm")
b.m("In visible light, the colour with the highest frequency (shortest wavelength) is,", "violet", "red", "green", "yellow")
b.m("In visible light, the colour with the lowest frequency is,", "red", "violet", "blue", "indigo")
b.group("Uses of Electromagnetic Waves")
b.m("Waves emitted by radioactive elements that can penetrate thick steel and are used to kill cancer cells are,", "gamma rays", "infrared rays", "radio waves", "microwaves")
b.m("Gamma rays are also used to,", "sterilise surgical instruments and food utensils", "cook food", "send TV remote signals", "take heat photographs")
b.m("Rays that pass easily through soft tissue but are absorbed by bone, used to photograph bones, are,", "X-rays", "radio waves", "infrared rays", "microwaves")
b.m("X-rays are produced by,", "high-speed electrons striking a metal target", "a magnetron", "radioactive decay only", "heated bodies")
b.m("Checking airline baggage without opening it uses,", "X-rays", "ultraviolet rays", "radio waves", "infrared rays")
b.m("Rays that help the body produce vitamin D but can cause skin cancer and cataract are,", "ultraviolet rays", "infrared rays", "microwaves", "radio waves")
b.m("Hidden marks on currency notes are checked in banks using,", "ultraviolet rays", "X-rays", "gamma rays", "radio waves")
b.m("Which animals can detect ultraviolet rays?", "bees", "elephants", "dogs", "frogs")
b.m("Radiation emitted by heated bodies and felt as warmth on the skin is,", "infrared", "ultraviolet", "gamma", "X-ray")
b.m("A television remote control uses,", "infrared radiation", "ultraviolet radiation", "X-rays", "gamma rays")
b.m("Heat photographs that help identify certain diseases use,", "infrared rays", "radio waves", "gamma rays", "ultraviolet rays")
b.m("Microwave ovens heat food because microwaves are absorbed by,", "water and fat in the food", "the metal walls", "the air inside", "the glass plate")
b.m("The device that produces microwaves in an oven or radar is the,", "magnetron", "transformer", "antenna", "tuning fork")
b.m("RADAR systems and mobile telephones use,", "microwaves", "gamma rays", "X-rays", "ultraviolet rays")
b.m("Long-distance radio communication uses radio waves whose amplitude or frequency is changed to carry information. Radio waves are sent and received by,", "antennas (aerials)", "magnetrons", "X-ray tubes", "microphones")
b.group("Sound and its Propagation")
b.m("The energy that produces the sensation of hearing is,", "acoustic (sound) energy", "light energy", "heat energy", "electric energy")
b.m("All sounds are produced by,", "vibrating objects", "electric charges only", "light", "magnets")
b.m("A loudspeaker produces sound by,", "vibrating a membrane that creates compressions and rarefactions", "emitting light", "heating the air", "producing radio waves")
b.m("As a sound wave travels through air, each air molecule,", "vibrates back and forth about a mean position", "travels with the wave to the listener", "stays perfectly still", "moves in a circle")
b.m("When air is pumped out of a bell jar containing a ringing bell, the sound,", "becomes fainter and finally cannot be heard", "becomes louder", "does not change", "changes pitch only")
b.m("The bell-jar experiment shows that sound,", "needs a medium and cannot travel through a vacuum", "travels faster in a vacuum", "is an electromagnetic wave", "travels only in solids")
b.m("Sound travels fastest through,", "steel", "water", "air", "a vacuum")
b.m("The approximate speed of sound in water is,", "1400 m s^{-1}", "330 m s^{-1}", "5000 m s^{-1}", "3 x 10^{8} m s^{-1}")
b.m("The speed of sound in dry air at 0 °C is about,", "330 m s^{-1}", "350 m s^{-1}", "1400 m s^{-1}", "3 x 10^{8} m s^{-1}")
b.m("When the temperature of air rises from 0 °C to 30 °C, the speed of sound,", "increases from about 330 to 350 m s^{-1}", "decreases", "stays the same", "becomes zero")
b.m("We see lightning before we hear thunder because,", "light travels much faster than sound", "sound travels faster than light", "the eye is closer to the lightning", "thunder happens later")
b.m("A snake detects the footsteps of its prey through,", "vibrations in the ground passed through its jaw bones", "its eyes", "its ears in the air", "infrared rays")
b.m("Whales communicate over long distances using,", "sound waves in water", "light", "radio waves", "infrared")
b.group("Characteristics of Sound")
b.m("The three main characteristics of sound are,", "pitch, loudness and quality", "speed, amplitude and colour", "frequency, period and mass", "volume, length and tension")
b.m("Pitch depends on the,", "frequency", "amplitude", "wave form", "speed")
b.m("Loudness depends on the,", "amplitude (energy carried)", "frequency", "wave form", "wavelength only")
b.m("Quality of sound depends on the,", "wave form", "amplitude", "frequency", "speed")
b.m("When the length of a vibrating hacksaw blade sticking out is increased, the pitch,", "decreases", "increases", "stays the same", "becomes infinite")
b.m("Middle C has a frequency of 256 Hz. Higher C has a frequency of,", "512 Hz", "128 Hz", "256 Hz", "1024 Hz")
b.m("The instrument that displays the wave form of a sound picked up by a microphone is the,", "cathode ray oscilloscope", "voltmeter", "ammeter", "spectroscope")
b.m("A piano and a violin playing the same note at the same loudness can still be told apart because of,", "quality (different wave forms)", "pitch", "loudness", "speed")
b.m("Plucking a guitar string harder makes the sound louder because,", "the amplitude increases", "the frequency increases", "the wavelength decreases", "the string becomes shorter")
b.m("On an oscilloscope, a higher-pitched sound shows,", "more waves on the screen (shorter period)", "taller waves only", "fewer waves on the screen", "a flat line")
b.group("Hearing Range and Ultrasound")
b.m("The hearing range of the human ear is about,", "20 Hz to 20 000 Hz", "2 Hz to 2000 Hz", "200 Hz to 200 000 Hz", "20 kHz to 40 kHz")
b.m("Sound with a frequency below 20 Hz is called,", "infrasound", "ultrasound", "supersonic", "audio")
b.m("Sound with a frequency above 20 000 Hz is called,", "ultrasound", "infrasound", "noise", "radio")
b.m("Elephants can hear,", "infrasound", "only ultrasound", "nothing below 1000 Hz", "gamma rays")
b.m("Dogs can hear sounds up to about,", "40 000 Hz", "20 Hz", "2000 Hz", "200 Hz")
b.m("Bats fly in the dark avoiding obstacles by,", "emitting ultrasound and detecting the echoes", "seeing infrared", "hearing infrasound from walls", "using radio waves")
b.m("SONAR stands for,", "Sound Navigation and Ranging", "Solar Navigation and Radar", "Sound Network and Radio", "Signal Over Noise And Range")
b.m("A ship's ultrasound pulse returns from the sea bed after 4 s. Speed of sound in sea water is 1500 m s^{-1}. The depth is,", "3000 m", "6000 m", "1500 m", "375 m")
b.m("Breaking bladder stones with ultrasound is called,", "lithotripsy", "radiotherapy", "sterilisation", "sonar")
b.m("Ultrasound can detect dangerous air gaps and cracks in aircraft parts because,", "it does not pass from a solid into an air gap", "it passes easily through air", "it is absorbed by metals", "it travels faster in air")
b.m("Ultrasound scanning is used to,", "observe a fetus in the womb and examine the heart", "kill cancer cells", "take heat photographs", "sterilise food")
b.group("Musical Instruments")
b.m("Musical sounds differ from noise because musical sounds,", "have a regular repeating wave form", "are always louder", "have no frequency", "travel faster")
b.m("The violin, sitar and guitar are,", "string instruments", "percussion instruments", "wind instruments", "electronic instruments")
b.m("Which factor does NOT affect the frequency of a string instrument?", "the colour of the string", "the length of the vibrating string", "the tension of the string", "the mass per unit length of the string")
b.m("The thabla, rabana and dawula are,", "percussion instruments", "string instruments", "wind instruments", "keyboard instruments")
b.m("In percussion instruments, the pitch depends on,", "the area and tension of the membrane or plate", "the length of an air column", "the colour of the drum", "the player's height")
b.m("The flute, trumpet and clarinet produce sound by vibrating,", "air columns", "strings", "membranes", "metal plates")
b.m("When the holes of a flute are opened one by one, the pitch changes because,", "the length of the vibrating air column changes", "the flute gets heavier", "the tension of the string changes", "the membrane area changes")
b.m("A ringing bell stops when held by hand because,", "the vibrations are stopped", "the hand absorbs light", "air is removed", "the pitch becomes too high")

spec = {
 "book": "Grade 11 Science — Part I",
 "chapter": "Chapter 4: Mechanical Waves",
 "strands": "Physics",
 "note": "Covers 4.1–4.3: mechanical waves (transverse and longitudinal); amplitude, wavelength, period, frequency and v = fλ; electromagnetic waves, the spectrum and uses; sound, its propagation and speed; pitch, loudness and quality; hearing range, infrasound and ultrasound; musical instruments.",
 "exp_title": "NUMERICAL PROBLEMS & ACTIVITIES",
 "exp_title_short": "Numerical Problems & Activities",
 "exp_instr": "Show your working. Take the speed of electromagnetic waves as 3 x 10^{8} m s^{-1}.",
 "mcqs": b.items,
 "oneword": [
  {"group":"Wave terms","q":"Wave that needs a material medium.","a":"Mechanical wave"},
  {"q":"Wave in which particles move perpendicular to the wave direction.","a":"Transverse wave"},
  {"q":"Wave in which particles move parallel to the wave direction.","a":"Longitudinal wave"},
  {"q":"Region where the coils of a slinky are bunched together.","a":"Compression"},
  {"q":"Region where the coils of a slinky are spread apart.","a":"Rarefaction"},
  {"q":"Maximum displacement of a particle from its mean position.","a":"Amplitude"},
  {"q":"Distance between two consecutive crests.","a":"Wavelength (λ)"},
  {"q":"Time for one complete oscillation.","a":"Period (T)"},
  {"q":"Number of oscillations per second.","a":"Frequency (f)"},
  {"q":"Unit of frequency.","a":"Hertz (Hz)"},
  {"group":"Electromagnetic waves","q":"Electromagnetic waves used to kill cancer cells.","a":"Gamma rays"},
  {"q":"Rays used to photograph bones.","a":"X-rays"},
  {"q":"Rays that help produce vitamin D in the skin.","a":"Ultraviolet rays"},
  {"q":"Radiation used by a TV remote control.","a":"Infrared radiation"},
  {"q":"Device that generates microwaves in an oven.","a":"Magnetron"},
  {"q":"Waves with the longest wavelength in the spectrum.","a":"Radio waves"},
  {"group":"Sound","q":"Sound characteristic that depends on frequency.","a":"Pitch"},
  {"q":"Sound characteristic that depends on amplitude.","a":"Loudness"},
  {"q":"Sound characteristic that depends on wave form.","a":"Quality (timbre)"},
  {"q":"Instrument that displays a sound's wave form.","a":"Cathode ray oscilloscope"},
  {"q":"Sound with frequency below 20 Hz.","a":"Infrasound"},
  {"q":"Sound with frequency above 20 000 Hz.","a":"Ultrasound"},
  {"q":"System used to find the depth of the sea with ultrasound.","a":"SONAR"},
  {"q":"Breaking kidney or bladder stones with ultrasound.","a":"Lithotripsy"},
 ],
 "experiments": [
  {"group":"Numerical problems","q":"A wave has a frequency of 25 Hz and a wavelength of 4 m. Find its speed and period.","a":"v = fλ = 25 x 4 = 100 m s^{-1}; T = 1/f = 1/25 = 0.04 s"},
  {"q":"A tuning fork of frequency 512 Hz produces sound in air at 340 m s^{-1}. Find the wavelength.","a":"λ = v/f = 340/512 = 0.66 m (about 0.66 m)"},
  {"q":"Find the wavelength of a radio station transmitting at 100 MHz (1 x 10^{8} Hz).","a":"λ = c/f = 3 x 10^{8} / 1 x 10^{8} = 3 m"},
  {"q":"A ship's echo from the sea bed returns after 2 s. The speed of sound in sea water is 1500 m s^{-1}. Find the depth.","a":"Distance travelled = 1500 x 2 = 3000 m (down and back); depth = 3000/2 = 1500 m"},
  {"q":"Thunder is heard 3 s after lightning is seen. Taking the speed of sound as 340 m s^{-1}, how far away was the lightning?","a":"Distance = 340 x 3 = 1020 m (light arrives almost instantly)"},
  {"group":"Activities","q":"How would you show the difference between transverse and longitudinal waves using a slinky?","a":"Tie ribbons on the slinky. Shake one end sideways: ribbons move perpendicular to the wave (transverse). Push and pull the end along its length: ribbons move back and forth along the wave, forming compressions and rarefactions (longitudinal)."},
  {"q":"Describe the bell-jar experiment and its conclusion.","a":"A ringing electric bell is placed in a bell jar connected to a vacuum pump. As air is pumped out the sound becomes fainter until it cannot be heard. Sound needs a medium and cannot travel through a vacuum."},
  {"q":"How does the pitch of a hacksaw blade clamped at one end change as the free length increases? Explain.","a":"Pitch decreases, because a longer vibrating length vibrates with a lower frequency, and pitch depends on frequency."},
  {"q":"Sketch and label the wave forms on an oscilloscope for (a) a loud and a soft note of the same pitch, (b) a high and a low note of the same loudness.","a":"(a) Same number of waves, loud note has larger amplitude (taller). (b) Same height, high note has more waves across the screen (shorter period)."},
  {"q":"Name the three types of musical instruments, give one example of each and state what controls the pitch.","a":"String (violin): length, tension and mass per unit length of the string. Percussion (thabla): area and tension of the membrane or plate. Wind (flute): length of the air column."},
 ],
 "diagrams": [],
}

if __name__ == "__main__":
    out = sys.argv[1]
    ans = sys.argv[2] if len(sys.argv) > 2 else out[:-4] + " - ANSWERS.pdf"
    build(spec, out, ans)
