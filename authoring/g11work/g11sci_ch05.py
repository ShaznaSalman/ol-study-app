# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_paper import build
from mcqkit import Bank

b = Bank(505)
b.group("Light and Objects")
b.m("Objects that give out their own light, such as a candle flame, are,", "luminous", "non-luminous", "opaque", "translucent")
b.m("We see a non-luminous object because,", "it reflects light that enters our eyes", "it emits its own light", "our eyes emit light", "it absorbs all light")
b.m("A material through which light passes clearly, such as glass, is,", "transparent", "opaque", "translucent", "luminous")
b.m("Tissue paper and oil paper, through which objects are seen unclearly, are,", "translucent", "transparent", "opaque", "luminous")
b.m("Bricks and stones, through which no light passes, are,", "opaque", "transparent", "translucent", "luminous")
b.m("A bundle of rays that meet at a point is a,", "convergent beam", "divergent beam", "parallel beam", "single ray")
b.m("A light ray is drawn as a straight line with an arrow head to show its,", "direction", "speed", "colour", "intensity")
b.group("Reflection by a Plane Mirror")
b.m("The imaginary line drawn perpendicular to a mirror at the point of incidence is the,", "normal", "principal axis", "incident ray", "focal line")
b.m("The angle between the incident ray and the normal is the,", "angle of incidence", "angle of reflection", "angle of refraction", "critical angle")
b.m("The second law of reflection states that,", "the angle of incidence equals the angle of reflection", "the incident ray is parallel to the mirror", "the reflected ray is always perpendicular to the mirror", "angles of incidence and reflection add up to 90°")
b.m("A ray strikes a plane mirror with an angle of incidence of 35°. The angle of reflection is,", "35°", "55°", "70°", "90°")
b.m("A ray makes an angle of 30° with the surface of a plane mirror. The angle of reflection is,", "60°", "30°", "90°", "120°")
b.m("A ray incident perpendicularly on a plane mirror,", "is reflected back along the same path", "passes through the mirror", "is reflected at 45°", "is absorbed")
b.m("The image formed by a plane mirror is,", "virtual and the same size as the object", "real and enlarged", "real and inverted", "virtual and diminished")
b.m("An image that cannot be formed on a screen is called,", "a virtual image", "a real image", "an inverted image", "a magnified image")
b.m("In a plane mirror, the distance of the image behind the mirror is,", "equal to the distance of the object in front", "twice the object distance", "half the object distance", "zero")
b.m("AMBULANCE is written reversed on the front of ambulances because plane mirror images show,", "lateral inversion", "magnification", "refraction", "total internal reflection")
b.group("Spherical Mirrors")
b.m("A mirror whose reflecting surface curves inward is a,", "concave mirror", "convex mirror", "plane mirror", "plano mirror")
b.m("Convex mirrors are used as rear-view mirrors in vehicles because they,", "give a small upright image of a wide area", "give enlarged images", "form real images", "focus sunlight")
b.m("Dentists use concave mirrors because they,", "give enlarged images of the teeth", "give diminished images", "show a wide area", "form no image")
b.m("The centre point of a spherical mirror's surface is called the,", "pole", "centre of curvature", "focus", "optical centre")
b.m("The centre of the sphere of which a spherical mirror is a part is the,", "centre of curvature", "pole", "focal point", "principal focus")
b.m("The line joining the pole and the centre of curvature is the,", "principal axis", "normal", "focal length", "radius")
b.m("Rays parallel to the principal axis of a concave mirror, after reflection,", "pass through the focal point", "pass through the centre of curvature", "diverge from the pole", "travel parallel to the axis")
b.m("Rays parallel to the principal axis of a convex mirror, after reflection,", "diverge as if coming from the focal point behind the mirror", "converge at the focal point in front", "return along the axis", "pass through the centre of curvature")
b.m("The focal point of a spherical mirror lies,", "midway between the pole and the centre of curvature", "at the centre of curvature", "at the pole", "twice as far as the centre of curvature")
b.m("A concave mirror has a radius of curvature of 40 cm. Its focal length is,", "20 cm", "40 cm", "80 cm", "10 cm")
b.m("The relationship between radius of curvature (r) and focal length (f) is,", "r = 2f", "f = 2r", "r = f", "r = f/2")
b.m("A ray passing through the centre of curvature of a concave mirror is,", "reflected back along its own path", "reflected parallel to the axis", "reflected through the focus", "absorbed")
b.m("A ray passing through the focal point towards a concave mirror is reflected,", "parallel to the principal axis", "back along its own path", "through the centre of curvature", "towards the pole")
b.group("Images by Concave Mirrors")
b.m("To find the focal length of a concave mirror roughly, you form a clear image of,", "a distant object (scene outside a window) on a screen", "a candle placed at the pole", "your face held very close", "a plane mirror")
b.m("An object placed between the pole and focal point of a concave mirror gives an image that is,", "virtual, upright and enlarged", "real, inverted and enlarged", "real, inverted and diminished", "virtual, upright and diminished")
b.m("An object placed at the focal point of a concave mirror forms its image,", "at infinity", "at the centre of curvature", "at the pole", "at the focal point")
b.m("An object between F and C of a concave mirror gives an image that is,", "real, inverted, enlarged and beyond C", "virtual, upright and enlarged", "real, inverted, diminished between F and C", "at infinity")
b.m("An object placed at the centre of curvature of a concave mirror gives an image that is,", "real, inverted, same size and at C", "virtual and enlarged", "real and diminished at F", "at infinity")
b.m("An object beyond C of a concave mirror gives an image that is,", "real, inverted, diminished, between F and C", "real, inverted, enlarged beyond C", "virtual, upright, enlarged", "at the pole")
b.m("The image of a very distant object formed by a concave mirror is,", "real, inverted, very small and at F", "virtual and upright", "at C and the same size", "at infinity")
b.m("A shaving mirror is used with the face placed,", "between the pole and the focal point", "beyond the centre of curvature", "at the centre of curvature", "at the focal point")
b.group("Images by Convex Mirrors")
b.m("Whatever the position of the object, a convex mirror always gives an image that is,", "virtual, upright and diminished", "real, inverted and enlarged", "real and the same size", "virtual and enlarged")
b.m("Convex mirrors are used in shops for security because they,", "show a large area in a small image", "magnify objects", "form real images on screens", "focus light on thieves")
b.m("A ray directed towards the centre of curvature of a convex mirror is,", "reflected back along its own path", "reflected through the focus", "reflected parallel to the axis", "transmitted through")
b.group("Refraction of Light")
b.m("The bending of light when it passes from one medium into another is,", "refraction", "reflection", "dispersion", "total internal reflection")
b.m("A pencil dipped in water appears bent because of,", "refraction", "reflection", "diffraction", "absorption")
b.m("Refraction occurs because,", "the speed of light differs in different media", "light changes colour", "light is absorbed", "the medium vibrates")
b.m("A ray incident at 90° to the surface (along the normal),", "passes straight through without bending", "bends towards the surface", "is totally reflected", "bends away from the normal")
b.m("A medium in which light travels more slowly is called,", "optically denser", "optically rarer", "opaque", "luminous")
b.m("When light passes from air into glass, it bends,", "towards the normal", "away from the normal", "along the surface", "back into air")
b.m("When light passes from glass into air, it bends,", "away from the normal", "towards the normal", "along the normal", "into the glass again")
b.m("The speed of light in water is about,", "225 000 km s^{-1}", "300 000 km s^{-1}", "124 000 km s^{-1}", "330 m s^{-1}")
b.m("In which medium does light travel slowest?", "diamond", "air", "water", "glass")
b.m("A coin at the bottom of a bucket of water appears,", "raised (apparent depth less than real depth)", "deeper than it is", "at its true depth", "invisible")
b.m("In the glass block experiment, the ray leaving the block is called the,", "emergent ray", "incident ray", "refracted ray", "normal")
b.m("For a rectangular glass block, the emergent ray is,", "parallel to the incident ray", "perpendicular to the incident ray", "along the normal", "totally reflected")
b.m("The first law of refraction states that the incident ray, the refracted ray and the normal,", "lie in the same plane", "are parallel", "are perpendicular to each other", "meet at the focus")
b.m("Snell's law states that, for two given media,", "sin i / sin r is constant", "i + r = 90°", "i = r", "sin i x sin r is constant")
b.m("The refractive index of glass relative to air is about,", "1.5", "1.33", "2.4", "1.0")
b.m("The refractive index of water relative to air is about,", "1.33", "1.5", "0.75", "3.0")
b.m("Refractive index has,", "no unit", "the unit m s^{-1}", "the unit degree", "the unit m")
b.m("A ray in air strikes glass with sin i = 0.6. If n = 1.5, sin r is,", "0.4", "0.9", "1.5", "0.6")
b.group("Total Internal Reflection")
b.m("Total internal reflection can occur only when light travels,", "from a denser to a rarer medium", "from a rarer to a denser medium", "along the normal", "through a vacuum")
b.m("The angle of incidence in the denser medium for which the angle of refraction is 90° is the,", "critical angle", "angle of reflection", "angle of emergence", "angle of deviation")
b.m("When the angle of incidence in the denser medium is greater than the critical angle, the light,", "is totally reflected back into the denser medium", "passes into the rarer medium", "travels along the boundary", "is absorbed")
b.m("The critical angle of water is about,", "49°", "42°", "24°", "90°")
b.m("Which material has the smallest critical angle?", "diamond", "water", "glass", "air")
b.m("Light travels long distances through an optical fibre by,", "repeated total internal reflection", "refraction only", "absorption", "diffraction")
b.m("The medical instrument that uses optical fibres to view internal organs is the,", "endoscope", "stethoscope", "microscope", "oscilloscope")
b.m("A 45°-90°-45° prism turns a ray through 90° because,", "the 45° angle of incidence inside the glass is greater than the critical angle", "glass absorbs light", "the ray refracts at every face", "the prism is a mirror coated with silver")
b.m("Prisms using total internal reflection are used in,", "binoculars, cameras and telescopes", "loudspeakers", "microwave ovens", "thermometers")
b.m("Optical fibres are now widely used in,", "telephone and Internet communication", "cooking", "weighing", "measuring temperature")
b.group("Lenses")
b.m("A lens changes the direction of light by,", "refraction", "reflection", "absorption", "total internal reflection only")
b.m("A lens with two outward-curved surfaces is,", "bi-convex", "bi-concave", "plano-concave", "plano-convex")
b.m("A lens with one flat surface and one inward-curved surface is,", "plano-concave", "plano-convex", "bi-convex", "bi-concave")
b.m("A ray passing through the optical centre of a lens,", "goes straight without bending", "passes through the focus", "is reflected back", "becomes parallel to the axis")
b.m("Parallel rays from the sun passing through a convex lens,", "converge to a point (the focus)", "diverge", "stay parallel", "are reflected")
b.m("A convex lens is also called a,", "converging lens", "diverging lens", "plane lens", "prism")
b.m("A concave lens makes parallel rays,", "diverge as if from the focal point", "converge to the focal point", "stay parallel", "reflect back")
b.m("The distance from the optical centre to the focal point of a lens is the,", "focal length", "radius of curvature", "principal axis", "object distance")
b.m("To find the focal length of a convex lens quickly, you focus,", "a clear image of a distant scene on a screen and measure the distance", "a candle at the optical centre", "the lens on a plane mirror only", "your eye")
b.m("A ray parallel to the principal axis of a convex lens, after refraction,", "passes through the focal point on the other side", "passes through the optical centre", "goes straight", "returns along its path")
b.m("A ray that passes through the focal point before a convex lens emerges,", "parallel to the principal axis", "through the other focus", "along its own path", "towards the optical centre")
b.group("Images by Lenses")
b.m("An object placed between the optical centre and F of a convex lens gives an image that is,", "virtual, upright and magnified", "real, inverted and magnified", "real, inverted and diminished", "virtual and diminished")
b.m("An object placed at F of a convex lens forms its image,", "at infinity", "at 2F", "at F on the same side", "at the optical centre")
b.m("An object between F and 2F of a convex lens gives an image that is,", "real, inverted, magnified and beyond 2F", "virtual and upright", "real, inverted, diminished between F and 2F", "the same size at 2F")
b.m("An object at 2F of a convex lens gives an image that is,", "real, inverted, same size at 2F on the other side", "virtual and enlarged", "at infinity", "diminished at F")
b.m("An object beyond 2F of a convex lens gives an image that is,", "real, inverted, diminished, between F and 2F", "real, inverted, enlarged beyond 2F", "virtual, upright, magnified", "at infinity")
b.m("A convex lens of focal length 10 cm. An object at 20 cm gives an image at,", "20 cm on the other side, same size", "10 cm", "infinity", "40 cm, magnified")
b.m("The largest real image from a convex lens is obtained when the object is placed,", "just beyond F", "at 2F", "far away", "between the lens and F")
b.m("A concave lens always forms an image that is,", "virtual, upright and diminished", "real and inverted", "real and magnified", "virtual and magnified")
b.m("A hand lens (simple microscope) is used with the object placed,", "closer to the lens than F", "at 2F", "beyond 2F", "at infinity")
b.m("In a camera, the image on the film is,", "real, inverted and diminished", "virtual and upright", "virtual and magnified", "real and magnified")
b.m("The image formed on the retina of the eye is,", "real and inverted", "virtual and upright", "virtual and inverted", "real and upright")
b.m("The compound microscope uses two lenses called the,", "objective and eyepiece", "convex and concave mirrors", "pole and focus", "prism and fibre")
b.m("If the direction of a light ray is reversed, it retraces its path. This is the principle of,", "reversibility of light", "rectilinear propagation", "total internal reflection", "lateral inversion")
b.m("A bag has convex lenses of focal lengths 10 cm, 20 cm and 25 cm. A simple way to identify them is to,", "focus a distant object on a screen with each and measure the distance", "weigh them", "look at their colour", "drop them in water")

b.group("Mixed Questions")
b.m("A convex lens has a focal length of 15 cm. To use it as a magnifying glass, the object must be placed,", "less than 15 cm from the lens", "exactly 30 cm from the lens", "more than 30 cm from the lens", "at 15 cm from the lens")
b.m("When light passes from water into glass, it bends towards the normal because glass is,", "optically denser than water", "optically rarer than water", "opaque", "a mirror")
b.m("The image seen in a plane mirror cannot be caught on a screen because,", "the reflected rays do not actually meet there", "the mirror absorbs the light", "it is too small", "it is inverted")
b.m("Which statement about a real image is correct?", "it can be formed on a screen", "it is always upright", "it is always larger than the object", "it is formed only by plane mirrors")
b.m("A projector forms a large image on a screen. The slide must be placed,", "between F and 2F of the convex lens", "inside F", "beyond 2F", "at the optical centre")
b.m("Diamonds sparkle mainly because their small critical angle causes,", "much total internal reflection", "absorption of light", "lateral inversion", "dispersion only by mirrors")
b.m("A ray from air strikes water at an angle of incidence of 0°. The angle of refraction is,", "0°", "90°", "49°", "45°")

spec = {
 "book": "Grade 11 Science — Part I",
 "chapter": "Chapter 5: Geometrical Optics",
 "strands": "Physics",
 "note": "Covers 5.1–5.4: luminous and non-luminous objects; reflection and plane mirrors; concave and convex mirrors, focal length and ray diagrams; refraction, laws of refraction and refractive index; critical angle, total internal reflection, optical fibres and prisms; convex and concave lenses, images and uses.",
 "exp_title": "RAY PROBLEMS, CALCULATIONS & ACTIVITIES",
 "exp_title_short": "Ray Problems & Activities",
 "exp_instr": "Answer each question; draw ray diagrams neatly where asked.",
 "mcqs": b.items,
 "oneword": [
  {"group":"Light","q":"Object that emits its own light.","a":"Luminous object"},
  {"q":"Material through which light passes but objects look unclear.","a":"Translucent"},
  {"q":"Line perpendicular to a surface at the point of incidence.","a":"Normal"},
  {"q":"Image that cannot be formed on a screen.","a":"Virtual image"},
  {"q":"Left-right reversal of a plane mirror image.","a":"Lateral inversion"},
  {"group":"Mirrors","q":"Centre point of the surface of a spherical mirror.","a":"Pole"},
  {"q":"Centre of the sphere of which the mirror is a part.","a":"Centre of curvature"},
  {"q":"Point where reflected parallel rays meet for a concave mirror.","a":"Principal focus (focal point)"},
  {"q":"Mirror used as a vehicle rear-view mirror.","a":"Convex mirror"},
  {"q":"Mirror used by dentists and for shaving.","a":"Concave mirror"},
  {"group":"Refraction","q":"Bending of light passing from one medium to another.","a":"Refraction"},
  {"q":"Ray that leaves a glass block.","a":"Emergent ray"},
  {"q":"Law stating sin i / sin r is constant.","a":"Snell's law"},
  {"q":"Constant sin i / sin r for two media.","a":"Refractive index"},
  {"q":"Angle of incidence giving an angle of refraction of 90°.","a":"Critical angle"},
  {"q":"Reflection of all light back into the denser medium.","a":"Total internal reflection"},
  {"q":"Thin glass thread carrying light by total internal reflection.","a":"Optical fibre"},
  {"q":"Instrument using optical fibres to see inside the body.","a":"Endoscope"},
  {"group":"Lenses","q":"Point through which rays pass undeviated in a lens.","a":"Optical centre"},
  {"q":"Lens that converges parallel rays.","a":"Convex lens"},
  {"q":"Lens that always gives virtual, upright, diminished images.","a":"Concave lens"},
  {"q":"Convex lens with a handle used to magnify.","a":"Hand lens (simple microscope)"},
  {"q":"Two lenses of a compound microscope.","a":"Objective and eyepiece"},
  {"q":"Principle that a reversed ray retraces its path.","a":"Principle of reversibility of light"},
 ],
 "experiments": [
  {"group":"Calculations","q":"A concave mirror has a radius of curvature of 30 cm. Find its focal length.","a":"f = r/2 = 30/2 = 15 cm"},
  {"q":"A ray passes from air into glass with angle of incidence 30° (sin 30° = 0.5). The refractive index of glass is 1.5. Find sin r.","a":"n = sin i / sin r, so sin r = sin i / n = 0.5/1.5 = 0.33 (r is about 19.5°)"},
  {"q":"In an experiment, sin i = 0.8 and sin r = 0.6 for light entering water from air. Find the refractive index of water.","a":"n = sin i / sin r = 0.8/0.6 = 1.33"},
  {"group":"Ray diagrams","q":"Draw a ray diagram for an object placed beyond C of a concave mirror and state the nature of the image.","a":"Use a ray parallel to the axis (reflects through F) and one through C (reflects back). Image: real, inverted, diminished, between F and C."},
  {"q":"Draw a ray diagram for an object between F and the lens of a convex lens. Describe the image.","a":"Ray parallel to axis refracts through F; ray through the optical centre goes straight; extend backwards. Image: virtual, upright, magnified, on the same side as the object."},
  {"q":"Complete ray diagrams for light in water striking the surface at (a) less than, (b) equal to and (c) greater than the critical angle.","a":"(a) refracts into air, bending away from the normal; (b) refracted ray grazes along the surface (r = 90°); (c) totally internally reflected back into the water with i = r."},
  {"group":"Activities","q":"Describe how to find the approximate focal length of a concave mirror.","a":"Point the mirror at a distant scene through a window; move a screen until a sharp inverted image forms; the mirror-to-screen distance is approximately the focal length."},
  {"q":"Describe the glass block (pin) experiment and state what it shows.","a":"Trace the block; place pins A and B on one side and C and D on the other in line with them; remove the block and join the points; draw normals. The ray bends towards the normal entering glass and away from it leaving; the emergent ray is parallel to the incident ray."},
  {"q":"How can you show that a convex mirror and a concave lens do not form real images?","a":"Try to catch the image of a candle on a screen at any distance: no image forms. The image is seen only by looking into the mirror or through the lens: virtual, upright and diminished."},
  {"q":"Explain why a fish in a pond appears higher to a man standing on the bank.","a":"Light from the fish bends away from the normal as it leaves water into air; the eye traces the rays back in straight lines, so the fish appears at a shallower (apparent) depth."},
 ],
 "diagrams": [],
}

if __name__ == "__main__":
    out = sys.argv[1]
    ans = sys.argv[2] if len(sys.argv) > 2 else out[:-4] + " - ANSWERS.pdf"
    build(spec, out, ans)
