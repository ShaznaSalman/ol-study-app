# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_paper import build
from mcqkit import Bank

b = Bank(1313)
b.group("Magnets and Magnetic Fields")
b.m("Which material is attracted by a magnet?", "iron", "plastic", "wood", "rubber")
b.m("A magnet whose magnetism exists only while a current flows is,", "an electromagnet", "a permanent magnet", "a compass", "a lodestone")
b.m("A magnet that keeps its magnetism is,", "a permanent magnet", "an electromagnet", "a solenoid without current", "a fuse")
b.m("The region around a magnet where it has an effect is its,", "magnetic field", "electric field", "gravitational field", "pole")
b.m("A compass needle, away from other magnets, points,", "north-south", "east-west", "upwards", "towards the nearest wall")
b.m("When glass, iron, plastic and a magnet are brought near a compass, the needle deflects only for the,", "magnet", "glass", "plastic", "iron piece (unmagnetised, far away)")
b.m("The compass was invented in the eleventh century AD by the,", "Chinese", "Greeks", "Egyptians", "Romans")
b.m("Some birds navigate using,", "the earth's magnetic field", "electric fields", "radio waves", "sound only")
b.m("A magnetic field is a quantity that has,", "both magnitude and direction", "magnitude only", "direction only", "no direction")
b.m("Magnets are used in,", "electric motors, magnetic cards and MRI machines", "thermometers only", "fuses", "batteries only")
b.m("Like magnetic poles,", "repel each other", "attract each other", "have no effect", "cancel")
b.m("Magnetic field lines outside a bar magnet run from,", "north pole to south pole", "south pole to north pole", "the middle to the ends", "nowhere")
b.group("Magnetic Effect of a Current")
b.m("The scientist who first observed a magnetic effect near a current-carrying wire was,", "Hans Christian Oersted", "Michael Faraday", "James Maxwell", "Isaac Newton")
b.m("A compass placed under a wire deflects when a current flows. When the current stops, the needle,", "returns to north-south", "keeps deflecting", "spins continuously", "reverses")
b.m("When the direction of current in the wire is reversed, the compass deflects,", "in the opposite direction", "in the same direction", "not at all", "upwards")
b.m("The direction of the magnetic field around a current-carrying wire depends on,", "the direction of the current", "the colour of the wire", "the length of the battery", "the room temperature")
b.m("Maxwell's corkscrew rule states that if the tip of a corkscrew moves in the direction of the current, the field is in the direction of,", "rotation of the corkscrew", "the current", "the north pole", "the wire's length")
b.m("In the right-hand grip rule, the thumb points in the direction of the,", "current", "magnetic field", "force", "motion")
b.m("In the right-hand grip rule, the curled fingers show the direction of the,", "magnetic field", "current", "force", "electrons")
b.m("In diagrams, a dot inside a circle represents a magnetic field,", "coming out of the page", "going into the page", "along the page", "of zero")
b.m("A cross inside a circle represents a field,", "going into the page", "coming out of the page", "parallel to the page", "of maximum strength only")
b.m("The magnetic field lines around a straight current-carrying wire are,", "concentric circles", "straight lines", "parallel to the wire", "spirals along the wire")
b.group("Force on a Current-Carrying Conductor")
b.m("A conductor carrying a current in a magnetic field,", "experiences a force", "becomes a magnet only", "melts", "is unaffected")
b.m("In the brass-rod activity, reversing the current makes the rod BC,", "move in the opposite direction", "move in the same direction", "stop permanently", "rise vertically")
b.m("Reversing the magnet's poles in that activity makes the rod,", "move in the opposite direction", "stay still", "move faster in the same direction", "heat up")
b.m("The force on a current-carrying conductor is largest when the current is,", "perpendicular to the magnetic field", "parallel to the field", "zero", "alternating at 0 Hz")
b.m("Which does NOT increase the force on a current-carrying conductor in a magnetic field?", "using a thinner card under the rods", "increasing the current", "increasing the length in the field", "using a stronger magnet")
b.m("The rule used to find the direction of the force on a current-carrying conductor is,", "Fleming's left-hand rule", "Fleming's right-hand rule", "the right-hand grip rule", "Lenz's rule")
b.m("In Fleming's left-hand rule, the first (index) finger points in the direction of the,", "magnetic field", "current", "force", "motion")
b.m("In Fleming's left-hand rule, the second (middle) finger points in the direction of the,", "current", "field", "force", "rotation")
b.m("In Fleming's left-hand rule, the thumb points in the direction of the,", "force (motion)", "current", "field", "electrons")
b.m("Instruments that work on the motor effect include,", "motors, loudspeakers and moving-coil meters", "transformers and generators", "fuses and switches", "solar cells")
b.group("Loudspeaker and DC Motor")
b.m("The main parts of a loudspeaker are a cone, a coil and a,", "ring magnet", "commutator", "transformer", "brush")
b.m("A loudspeaker produces sound because,", "a varying current makes the coil and cone vibrate in the magnetic field", "the magnet heats the air", "the cone produces electricity", "the coil is a resistor")
b.m("A DC motor converts,", "electrical energy into kinetic energy", "kinetic energy into electrical energy", "heat into electricity", "sound into electricity")
b.m("Toy cars, electric cars and electric trains use,", "DC motors", "transformers", "dynamos only", "loudspeakers")
b.m("In a simple home-made motor, insulation is removed from only one side of each end of the coil so that,", "current flows only in one half-turn and the coil keeps turning one way", "the coil does not heat", "the magnet stays cool", "no current flows at all")
b.m("The two opposite forces on the sides of a motor coil form a,", "couple", "single force", "pressure", "moment of zero")
b.m("The coil wound on an iron core in a motor is the,", "armature", "commutator", "brush", "field magnet only")
b.m("In a DC motor, the part that reverses the current in the coil every half turn is the,", "split-ring commutator", "slip ring", "brush", "magnet")
b.m("The brushes of a motor,", "keep contact with the rotating commutator without rotating", "rotate with the coil", "produce the magnetic field", "insulate the coil")
b.m("If the battery terminals of a DC motor are reversed, the motor,", "rotates in the opposite direction", "stops permanently", "rotates faster", "becomes a generator")
b.m("Which change makes a DC motor turn faster?", "a stronger magnet or more current", "fewer turns of wire", "a weaker magnet", "a smaller current")
b.group("Electromagnetic Induction")
b.m("Producing an e.m.f. by moving a conductor in a magnetic field (or changing the field) is,", "electromagnetic induction", "the motor effect", "electrolysis", "magnetisation")
b.m("Electromagnetic induction was discovered by,", "Michael Faraday (1831)", "Oersted", "Fleming", "Maxwell")
b.m("When a magnet is pushed into a coil connected to a galvanometer,", "the galvanometer deflects", "nothing happens", "the coil melts", "the magnet loses its poles")
b.m("When the magnet is held still inside the coil, the galvanometer,", "shows no deflection", "shows maximum deflection", "deflects continuously", "reverses")
b.m("When the magnet is pulled out of the coil, the galvanometer deflects,", "in the opposite direction to when it was pushed in", "in the same direction", "not at all", "twice as much always")
b.m("An e.m.f. is induced in a coil only when,", "the magnetic field lines linked with the coil change", "the coil is stationary in a steady field", "the coil is made of plastic", "there is a battery in the circuit")
b.m("Moving the magnet faster into the coil gives,", "a larger deflection", "a smaller deflection", "no deflection", "a reversed deflection only")
b.m("Which factor does NOT affect the induced e.m.f.?", "the colour of the magnet", "the number of turns of the coil", "the strength of the magnet", "the speed of motion")
b.m("The induced e.m.f. is proportional to,", "the rate of change of magnetic field lines linked with the coil", "the mass of the magnet", "the resistance of the galvanometer", "the time the magnet is still")
b.m("The rule used to find the direction of the induced current in a moving conductor is,", "Fleming's right-hand rule", "Fleming's left-hand rule", "the corkscrew rule", "the grip rule")
b.m("In Fleming's right-hand rule, the thumb shows the direction of,", "motion of the conductor", "the induced current", "the magnetic field", "the force on electrons")
b.m("In Fleming's right-hand rule, the middle finger shows the direction of,", "the induced current", "motion", "the field", "the force")
b.m("Credit cards and office entry cards use,", "electromagnetic induction (magnetic strips)", "electrolysis", "photosynthesis", "radioactivity")
b.m("Most of the world's electricity is generated by,", "electromagnetic induction in generators", "batteries", "solar cells only", "static electricity")
b.group("Generators")
b.m("A generator converts,", "kinetic energy into electrical energy", "electrical energy into kinetic energy", "chemical energy into heat", "light into sound")
b.m("In an AC generator, the ends of the coil are connected to,", "two slip rings", "a split-ring commutator", "a transformer", "a diode")
b.m("The brushes in a generator are usually made of,", "carbon", "copper wire", "iron", "plastic")
b.m("The output of a simple generator with slip rings is,", "alternating current", "direct current", "no current", "static charge")
b.m("A generator with a split-ring commutator produces,", "direct current (in one direction)", "alternating current", "no current", "mains voltage always")
b.m("A bicycle dynamo produces electricity by,", "rotating a magnet near a coil", "chemical reactions", "solar energy", "friction heating")
b.m("Which change increases the output of a generator?", "rotating the coil faster", "fewer turns", "a weaker magnet", "slower rotation")
b.m("In a generator, the current changes direction every,", "half turn of the coil", "full turn", "ten turns", "never")
b.group("Transformers")
b.m("A transformer works only with,", "alternating current", "direct current", "static charge", "batteries")
b.m("A transformer has two coils on a common soft iron core called the,", "primary and secondary coils", "anode and cathode", "armature and commutator", "brushes and rings")
b.m("A transformer that increases the voltage is a,", "step-up transformer", "step-down transformer", "rectifier", "generator")
b.m("In a step-up transformer, the secondary coil has,", "more turns than the primary", "fewer turns than the primary", "the same number of turns", "no turns")
b.m("The transformer equation is,", "Vs / Vp = Ns / Np", "Vs / Vp = Np / Ns", "Vs x Vp = Ns x Np", "Vs = Vp")
b.m("A transformer has 100 primary turns and 500 secondary turns. With 230 V input, the output is,", "1150 V", "46 V", "230 V", "500 V")
b.m("A transformer changes 230 V to 11.5 V. If the primary has 2000 turns, the secondary has,", "100 turns", "40 000 turns", "1000 turns", "20 turns")
b.m("Phone chargers contain a,", "step-down transformer (and a rectifier)", "step-up transformer", "generator", "motor only")
b.m("Electricity is transmitted at high voltage because,", "the current is smaller, so less energy is lost as heat in the cables", "it is safer for homes", "it travels faster", "it is cheaper to generate")
b.m("A transformer does not work with a steady DC supply because,", "the magnetic field does not change, so no e.m.f. is induced", "DC is too strong", "the coils melt", "DC has no voltage")
b.m("The core of a transformer is made of soft iron to,", "concentrate the magnetic field linking the coils", "insulate the coils", "make it heavier", "store charge")
b.m("An induction cooker heats a pot using,", "a rapidly changing magnetic field that induces currents in the pot", "a flame", "infrared lamps", "steam")

b.group("Mixed Questions")
b.m("A strong electromagnet is used to lift scrap iron because,", "its magnetism can be switched off to release the iron", "it is always magnetic", "it repels iron", "it is lighter")
b.m("Which change makes an electromagnet stronger?", "more turns of wire and a larger current", "fewer turns", "a plastic core", "a smaller current")
b.m("The core of an electromagnet is usually made of,", "soft iron", "steel", "copper", "aluminium")
b.m("A coil of wire carrying a current (solenoid) behaves like,", "a bar magnet", "a capacitor", "a diode", "a transformer")
b.m("A current flows from A to B through a wire. By the corkscrew rule the field, seen from A, is,", "clockwise", "anticlockwise", "along the wire", "zero")
b.m("Moving-coil ammeters and voltmeters work on the,", "motor effect", "heating effect", "chemical effect", "photoelectric effect")
b.m("In a motor, the forces on the two sides of the coil are,", "equal and opposite", "in the same direction", "zero", "along the axle")
b.m("Hybrid and electric cars use,", "DC motors", "transformers only", "loudspeakers", "dynamos only")
b.m("When a conductor moves parallel to the magnetic field lines, the induced e.m.f. is,", "zero", "maximum", "doubled", "reversed")
b.m("The induced current in a coil is larger when the coil has,", "more turns", "fewer turns", "no core", "thicker insulation only")
b.m("A centre-zero galvanometer is used in induction experiments because,", "the current can flow in either direction", "it measures voltage only", "it has no needle", "it is cheaper")
b.m("Electricity in power stations is produced by turning generators with,", "steam or water turbines", "batteries", "solar cells only", "transformers")
b.m("The slip rings of an AC generator,", "rotate with the coil and keep contact with fixed brushes", "reverse the current", "are fixed to the magnet", "store charge")
b.m("A transformer with Np = 1000 and Ns = 100 is a,", "step-down transformer", "step-up transformer", "generator", "motor")
b.m("A step-down transformer gives 23 V from 230 V. The turns ratio Ns : Np is,", "1 : 10", "10 : 1", "1 : 1", "1 : 230")
b.m("If a transformer's input is DC from a battery, the output is,", "zero (after the instant of switching)", "doubled", "the same DC", "AC at 50 Hz")
b.m("The national grid steps up voltage near power stations using,", "step-up transformers", "step-down transformers", "rectifiers", "fuses")
b.m("Near homes the voltage is reduced to 230 V by,", "step-down transformers", "step-up transformers", "generators", "motors")
b.m("A bar magnet is dropped through a coil connected to a galvanometer. The needle,", "deflects one way then the other", "does not move", "deflects only one way", "spins")
b.m("Which energy change happens in a loudspeaker?", "electrical to sound (kinetic)", "sound to electrical", "light to sound", "heat to electrical")
b.m("A microphone does the reverse of a loudspeaker by using,", "electromagnetic induction", "the heating effect", "electrolysis", "photosynthesis")
b.m("Which device uses both a magnet and a coil to convert motion into electricity?", "a bicycle dynamo", "a filament bulb", "a fuse", "an LED")
b.m("MRI machines in hospitals use,", "very strong magnetic fields", "X-rays", "ultrasound only", "gamma rays")
b.m("Like poles of two magnets brought together,", "repel", "attract", "stick together", "lose their magnetism")

spec = {
 "book": "Grade 11 Science — Part II",
 "chapter": "Chapter 13: Electromagnetism and Electromagnetic Induction",
 "strands": "Physics",
 "note": "Covers 13.1–13.3: magnets and magnetic fields; the magnetic effect of a current (Oersted, corkscrew and right-hand grip rules); force on a current in a magnetic field (Fleming's left-hand rule), loudspeaker and DC motor; electromagnetic induction (Faraday, factors, Fleming's right-hand rule), generators and transformers.",
 "exp_title": "RULES, PROBLEMS & ACTIVITIES",
 "exp_title_short": "Rules, Problems & Activities",
 "exp_instr": "Answer each question; apply the correct rule and show working for calculations.",
 "mcqs": b.items,
 "oneword": [
  {"group":"Magnetism","q":"Magnet that works only while current flows.","a":"Electromagnet"},
  {"q":"Region around a magnet where it has an effect.","a":"Magnetic field"},
  {"q":"Scientist who discovered the magnetic effect of a current.","a":"Oersted"},
  {"q":"Rule: thumb along current, fingers show field.","a":"Right-hand grip rule"},
  {"q":"Symbol for a field coming out of the page.","a":"A dot in a circle"},
  {"group":"Motor effect","q":"Rule for the direction of force on a current in a field.","a":"Fleming's left-hand rule"},
  {"q":"Device that changes a varying current into sound.","a":"Loudspeaker"},
  {"q":"Coil on an iron core in a motor.","a":"Armature"},
  {"q":"Part that reverses the current in a DC motor coil.","a":"Split-ring commutator"},
  {"q":"Parts that press on the commutator.","a":"Brushes"},
  {"q":"Energy change in a motor.","a":"Electrical to kinetic"},
  {"group":"Induction","q":"Producing an e.m.f. by a changing magnetic field.","a":"Electromagnetic induction"},
  {"q":"Discoverer of electromagnetic induction.","a":"Michael Faraday"},
  {"q":"Rule for the direction of induced current.","a":"Fleming's right-hand rule"},
  {"q":"Rings used in an AC generator.","a":"Slip rings"},
  {"q":"Energy change in a generator.","a":"Kinetic to electrical"},
  {"q":"Device that changes AC voltage.","a":"Transformer"},
  {"q":"Transformer with more secondary turns than primary.","a":"Step-up transformer"},
  {"q":"Material of a transformer core.","a":"Soft iron"},
  {"q":"Equation for an ideal transformer.","a":"Vs/Vp = Ns/Np"},
 ],
 "experiments": [
  {"group":"Rules","q":"State Fleming's left-hand rule.","a":"Hold the thumb, first finger and second finger of the left hand at right angles: first finger = field, second finger = current, thumb = force (motion)."},
  {"q":"State Fleming's right-hand rule.","a":"Thumb, first and second fingers of the right hand at right angles: thumb = motion of the conductor, first finger = field, second finger = induced current."},
  {"q":"How does the right-hand grip rule give the direction of the field around a wire?","a":"Grip the wire with the right hand so the thumb points along the current; the curled fingers show the direction of the circular magnetic field lines."},
  {"group":"Activities","q":"Describe Oersted's experiment with a compass under a wire and its conclusion.","a":"A wire along north-south above a compass: when current flows the needle deflects; reversing the current reverses the deflection; switching off returns it. A current produces a magnetic field whose direction depends on the current."},
  {"q":"In the brass-rod (catapult) activity, give two ways to make the rod move in the opposite direction.","a":"Reverse the direction of the current, or reverse the magnetic field (swap the poles)."},
  {"q":"In the coil-and-magnet activity, list when the galvanometer deflects and what affects the size of the deflection.","a":"It deflects when the magnet moves into or out of the coil (or the coil moves), not when both are still. Larger with faster motion, more turns and a stronger magnet."},
  {"group":"Motor and generator","q":"Explain the function of the split-ring commutator in a DC motor.","a":"It reverses the current in the coil every half turn so the couple always turns the coil in the same direction."},
  {"q":"Compare an AC generator and a DC motor in terms of energy change and the rings used.","a":"Generator: kinetic → electrical, slip rings (gives AC). DC motor: electrical → kinetic, split-ring commutator."},
  {"group":"Transformers","q":"A transformer has 400 primary turns and 20 secondary turns. Find the output voltage from 230 V and say what type it is.","a":"Vs = Vp x Ns/Np = 230 x 20/400 = 11.5 V; step-down."},
  {"q":"Why is electricity transmitted at high voltage and why must transformers use AC?","a":"High voltage means low current, so less heat is wasted in the cables. A transformer needs a changing magnetic field to induce an e.m.f., which only AC provides."},
 ],
 "diagrams": [],
}

if __name__ == "__main__":
    out = sys.argv[1]
    ans = sys.argv[2] if len(sys.argv) > 2 else out[:-4] + " - ANSWERS.pdf"
    build(spec, out, ans)
