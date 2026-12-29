"""Automatisch geschriebene, gegen Wikipedia gepruefte Fakten (scripts/faktenbank_nachfuellen.py). Nicht von Hand ordnen."""

NEU = [{'category': 'Astronomie',
  'title': 'Die Sonne besitzt 99,86 % der Masse unseres Systems',
  'hook': 'Fast die gesamte Masse des Sonnensystems steckt in ihr.',
  'body': 'Die Sonne wirkt gigantisch, doch ihr wahrer Anteil am Sonnensystem ist noch '
          'erstaunlicher. Sie vereinigt rund 99,86 Prozent der gesamten Masse des Sonnensystems in '
          'sich. Sämtliche Planeten, Zwergplaneten, Monde, Asteroiden und Kometen machen zusammen '
          'nur mickrige 0,14 Prozent aus. Den allergrößten Teil dieses winzigen Rests nimmt der '
          'Jupiter ein. Die Erde ist im Vergleich zur Masse der Sonne ein absolut verschwindend '
          'kleiner Punkt im All.',
  'cta': 'Hättest du gedacht, dass die Erde im Vergleich so unbedeutend ist?',
  'tags': ['Astronomie', 'Sonne', 'Weltall', 'Sonnensystem', 'Wissen'],
  'sources': ['NASA: Sun Fact Sheet', 'DLR: Die Sonne'],
  'image_prompts': ['Cinematic view of the glowing bright Sun dominating space, realistic space '
                    'imagery, no text',
                    '3D solar system diagram showing tiny planets next to a massive glowing Sun, '
                    'high detail, no text',
                    'Jupiter and gas giants visible as tiny dots in front of the giant Sun '
                    'surface, photorealistic, no text',
                    'Planet Earth tiny in dark space with lens flare from the Sun, ultra high '
                    'resolution, no text']},
 {'category': 'Psychologie',
  'title': 'Dieser Horoskop-Trick täuscht fast jeden',
  'hook': 'Ein Text aus der Zeitung passt angeblich perfekt zu dir.',
  'body': 'Der Psychologe Bertram Forer gab 1948 seinen Studenten einen Persönlichkeitstest. Nach '
          'der Auswertung überreichte er jedem Teilnehmer ein angeblich individuelles '
          'Persönlichkeitsprofil. Auf einer Skala von null bis fünf sollten sie bewerten, wie '
          'treffend die Beschreibung war. Der Durchschnitt lag bei 4,26 Punkten. Das Erstaunliche: '
          'Alle Studenten hatten exakt denselben Text erhalten, den Forer aus Horoskopen '
          'zusammengestellt hatte. Dieses Phänomen nennt man Barnum-Effekt. Menschen neigen dazu, '
          'vage Aussagen über sich selbst als hochpräzise zu empfinden.',
  'cta': 'Glaubst du manchmal an dein Horoskop?',
  'tags': ['Psychologie', 'BarnumEffekt', 'Horoskop', 'Täuschung', 'Experiment'],
  'sources': ['Journal of Abnormal and Social Psychology: The fallacy of personal validation',
              'Britannica: Barnum effect'],
  'image_prompts': ['A vintage 1940s university lecture hall with students reading paper '
                    'documents, sepia tones, realistic, no text',
                    'A printed psychological evaluation sheet lying on an old wooden desk with a '
                    'fountain pen, shallow depth of field, no text',
                    'Astrological symbols and personality traits subtly merging in abstract light, '
                    'elegant concept art, no text',
                    'A close-up of a student thoughtfully reading a document under a desk lamp, '
                    'cinematic, no text']},
 {'category': 'Astronomie',
  'title': 'Uranus rollt seitlich um die Sonne',
  'hook': 'Dieser Planet liegt beim Kreisen komplett auf der Seite.',
  'body': 'Während die meisten Planeten wie ein Kreisel um die Sonne wandern, rollt Uranus '
          'buchstäblich auf seiner Umlaufbahn. Seine Rotationsachse ist um rund 98 Grad gekippt. '
          'Vermutlich kippte eine gewaltige Kollision mit einem Protoplaneten in der Frühzeit des '
          'Sonnensystems den Eisriesen um. Diese extreme Schieflage sorgt für bizarre '
          'Jahreszeiten. Ein Umlauf um die Sonne dauert 84 Erdjahre. Dadurch herrscht an jedem Pol '
          'abwechselnd 42 Jahre lang ununterbrochen Tag und danach 42 Jahre lang völlige '
          'Dunkelheit.',
  'cta': 'Könntest du 42 Jahre Dauernacht aushalten?',
  'tags': ['Uranus', 'Planeten', 'Sonnensystem', 'Weltall', 'Astronomie'],
  'sources': ['NASA: Uranus In Depth', 'ESA: The tilted giant Uranus'],
  'image_prompts': ['Realistic render of Uranus tilted on its side orbiting in space, rings '
                    'visible, dark background, no text',
                    'Diagram-style view of the solar system showing the unusual 98 degree tilt of '
                    'planet Uranus, no text',
                    'Close-up of the pale cyan atmosphere of Uranus with faint rings and distant '
                    'sun, no text',
                    'Artistic depiction of a giant protoplanet colliding with the early planet '
                    'Uranus in deep space, no text']},
 {'category': 'Psychologie',
  'title': 'Deine Augen können dein Gehör austricksen',
  'hook': 'Was du siehst, verändert direkt, was du hörst.',
  'body': 'Im Jahr 1976 entdeckten die Forscher Harry McGurk und John MacDonald eine faszinierende '
          'Täuschung. Spielt man einem Menschen den Ton einer Stimme vor, die Ba-ba sagt, zeigt '
          'dazu aber ein Video von Lippen, die Ga-ga formen, passiert etwas Verblüffendes. Das '
          'Gehirn verschmilzt beide Signale zu einem völlig neuen Laut: Der Hörer nimmt ganz '
          'deutlich Da-da wahr. Selbst wenn man den Trick kennt, lässt sich die optische Täuschung '
          'des Gehörs kaum ausschalten.',
  'cta': 'Vertraust du deinen Augen oder deinen Ohren mehr?',
  'tags': ['Psychologie', 'McGurk-Effekt', 'Wahrnehmung', 'Gehirn', 'Sinne'],
  'sources': ['Nature: Hearing lips and seeing voices (1976)'],
  'image_prompts': ['Extreme close-up of human lips pronouncing a syllable in a brightly lit '
                    'studio, no text',
                    'Illustration of an acoustic sound wave colliding with visual light rays '
                    'inside a human ear, no text',
                    'A test person wearing headphones watching a video monitor in a psychology '
                    'lab, no text',
                    'Abstract art of sensory signals from eyes and ears merging into a human '
                    'brain, no text']},
 {'category': 'Geschichte',
  'title': 'Der kürzeste Krieg dauerte keine 45 Minuten',
  'hook': 'Dieser Krieg war nach nur 38 Minuten vorbei.',
  'body': 'Am 27. August 1896 brach der Britisch-Sansibarische Krieg aus. Nach dem Tod des Sultans '
          'übernahm dessen Cousin Chalid ibn Barghasch ohne britische Zustimmung den Palast. Die '
          'Briten stellten ein Ultimatum. Als Barghasch sich weigerte abzutreten, eröffneten '
          'britische Kriegsschiffe das Feuer. Sie zerstörten den Palast und versenkten die '
          'königliche Jacht. Nach nur 38 bis 45 Minuten kapitulierten die Verteidiger. Der '
          'Konflikt gilt als der kürzeste dokumentierte Krieg der Weltgeschichte.',
  'cta': 'Hättest du gedacht, dass ein Krieg so schnell enden kann?',
  'tags': ['Geschichte', 'Sansibar', 'Krieg', 'Weltrekord', 'Großbritannien'],
  'sources': ['Encyclopaedia Britannica: Anglo-Zanzibar War',
              'Guinness World Records: Shortest war'],
  'image_prompts': ['Historical British navy warships lined up near a coastal palace in 1896, '
                    'cinematic lighting, no text',
                    'Old palace of Zanzibar with smoke rising from artillery impact, vintage '
                    'photograph style, no text',
                    'Royal wooden yacht sinking in the harbor under a cloudy sky in late 19th '
                    'century, no text',
                    'British colonial officers standing on deck looking through binoculars at the '
                    'coast, historical reenactment style, no text']},
 {'category': 'Natur',
  'title': 'Die Jagdtechnik des Schützenfisches',
  'hook': 'Du sitzt als Insekt auf einem Blatt und wirst von unten nass',
  'body': 'Unter dir wartet ein Schützenfisch. Der muss gar nicht aus dem Wasser springen, um dich '
          'zu erwischen. Er zielt mit dem Maul und schießt einen Wasserstrahl nach oben. Der '
          'Treffer kann dich vom Blatt ins Wasser befördern. Das Spannende daran ist, wie genau '
          'dieser Fisch seinen Schuss steuert. Je nachdem, wie weit das Ziel entfernt ist, '
          'verändert er die Form des Wasserstrahls.',
  'cta': 'Hättest du mit einem Angriff von unten gerechnet?',
  'tags': ['Schützenfisch', 'Meeresbiologie', 'Jagdtechnik', 'Tropische Fische', 'Naturwissen'],
  'sources': ['Gerullis & Schuster · Current Biology (2014)', 'PMID 25201684'],
  'image_prompts': ['An archerfish shooting a jet of water at an insect on a leaf, underwater '
                    'view, no text',
                    'Close up of an archerfish mouth near the water surface, realistic, no text',
                    'Tropical mangrove estuary with shallow brackish water, no text',
                    'An insect on a green plant stem above the water surface, no text']},
 {'category': 'Natur',
  'title': 'Das Geheimnis des Narwal-Stoßzahns',
  'hook': 'Das Horn dieses Wals ist eigentlich ein Zahn',
  'body': 'Wenn du einen Narwal von der Seite siehst, verstehst du sofort, warum er an ein Einhorn '
          'erinnert. Bei den Männchen wächst ein Zahn zu einem langen, spiralförmigen Stoßzahn '
          'heran. Wozu der gut ist? Laut der US-Meeresbehörde NOAA können die Männchen an der '
          'Größe der Stoßzähne abschätzen, wer in der Rangordnung weiter oben steht. Vielleicht '
          'hilft ihnen der Zahn sogar dabei, Veränderungen im Wasser zu spüren.',
  'cta': 'Hättest du bei einem Zahn an ein Sinnesorgan gedacht?',
  'tags': ['Narwal', 'Arktis', 'Zahnwale', 'Meeresbiologie', 'Ozean'],
  'sources': ['NOAA Fisheries · Narwhal', 'fisheries.noaa.gov/species/narwhal'],
  'image_prompts': ['A narwhal swimming in the Arctic ocean near ice floes, no text',
                    "Close up of a narwhal's spiral tusk underwater, no text",
                    'A narwhal showing its dark back and spotted sides, no text',
                    'An illustration of narwhal anatomy showing the blubber layer, no text']},
 {'category': 'Natur',
  'title': 'Das Leben des Nacktmulls',
  'hook': 'Ein Nagetier mit ungewöhnlichen Fähigkeiten.',
  'body': 'Der Nacktmull lebt in unterirdischen Bauten in Ostafrika. Er gehört zur Ordnung der '
          'Nagetiere. Diese Tiere leben in eusozialen Kolonien. Ihr Körper ist fünf bis fünfzehn '
          'Zentimeter lang und wiegt 30 bis 50 Gramm. Die Haut ist braun-rosa und faltig. Das '
          'hilft bei der Bewegung in engen Gängen. Mit großen Nagezähnen graben sie im Boden. Die '
          'Kaumuskulatur macht etwa 25 Prozent der Gesamtmuskelmasse aus. Um Sauerstoff zu sparen, '
          'haben sie eine niedrige Stoffwechselrate und ein spezielles Hämoglobin.',
  'cta': 'Welches Merkmal des Nacktmulls hat dich überrascht?',
  'tags': ['Nacktmull', 'Nagetiere', 'Ostafrika', 'Biologie', 'Eusozialität'],
  'sources': ['Wikipedia · Nacktmull'],
  'image_prompts': ['A naked mole rat in a dark underground tunnel, no text',
                    'Close up of naked mole rat teeth and snout, no text',
                    'A colony of naked mole rats huddling together in a nest, no text',
                    'A naked mole rat digging through dry earth, no text']},
 {'category': 'Natur',
  'title': 'Das Geheimnis des Axolotls',
  'hook': 'Ein Tier, das niemals erwachsen wird.',
  'body': 'Der Axolotl bleibt sein Leben lang eine Larve. Er durchläuft keine Metamorphose und '
          'lebt rein aquatisch. Dieses Phänomen nennt man Neotenie. Er erreicht die '
          'Geschlechtsreife, ohne seine äußere Gestalt zu verändern. Die Tiere stammen aus Mexiko, '
          'aus den Seen Xochimilco und Chalco. Ihr Genom ist mit 32 Milliarden Basenpaaren zehnmal '
          'so groß wie das menschliche. Ein besonderes Merkmal ist die Regeneration. Axolotl '
          'können Gliedmaßen, Organe und sogar Teile des Gehirns oder Herzens vollständig '
          'wiederherstellen.',
  'cta': 'Hättest du gedacht, dass ihr Genom so groß ist?',
  'tags': ['Axolotl', 'Amphibien', 'Biologie', 'Mexiko', 'Wissenschaft'],
  'sources': ['Wikipedia · Axolotl'],
  'image_prompts': ['A pink axolotl swimming in dark water with visible external gills, no text',
                    'Close up of an axolotl head showing small lidless eyes and wide mouth, no '
                    'text',
                    'An axolotl in a natural lake environment with aquatic plants, no text',
                    'Microscopic view of DNA strands representing a large genome, no text']},
 {'category': 'Natur',
  'title': 'Das Okapi und seine Verwandtschaft',
  'hook': 'Ein Tier aus dem Regenwald mit einer besonderen Form.',
  'body': 'Das Okapi lebt im Regenwald der Demokratischen Republik Kongo. Es gehört zur Familie '
          'der Giraffenartigen. Trotz der Verwandtschaft mit der Giraffe sieht sein Körper eher '
          'wie der eines typischen Huftiers aus. Die Färbung ist rotbraun, schwarz und weiß. Das '
          'Tier hat einen langen Hals und eine lange Zunge. Mit der blauen Zunge kann es bis zu 25 '
          'cm weit strecken. Damit reinigt es Augen oder die Nase. Es wurde erst im Jahr 1901 als '
          'Großsäugetier beschrieben.',
  'cta': 'Wusstest du, dass das Okapi mit Giraffen verwandt ist?',
  'tags': ['Okapi', 'Regenwald', 'Kongo', 'Giraffenartige', 'Natur'],
  'sources': ['Wikipedia · Okapi'],
  'image_prompts': ['An okapi standing in the tropical rainforest of the Congo, reddish-brown fur '
                    'with white stripes on legs, no text',
                    "Close up of an okapi's face showing its long blue tongue, forest background, "
                    'no text',
                    'A male okapi with small hair-covered horns on its head, side view, no text',
                    'An okapi walking on a forest path, dappled sunlight through trees, no text']},
 {'category': 'Natur',
  'title': 'Das Leben der Quokkas',
  'hook': 'Diese Beuteltiere leben in Australien.',
  'body': 'Das Quokka gehört zur Familie der Kängurus. Es hat eine Kopf-Rumpf-Länge von 48 bis 60 '
          'cm und wiegt zwei bis fünf Kilogramm. Die Tiere sind nachtaktiv und schlafen tagsüber '
          'in Pflanzendickichten. Auf Rottnest Island leben sie oft in Familiengruppen. Männchen '
          'etablieren dort eine Rangordnung. Quokkas sind Pflanzenfresser und nutzen einen '
          'mehrkammerigen Magen. Die Tragzeit beträgt 26 bis 28 Tage. Ein Jungtier verlässt den '
          'Beutel nach etwa 175 bis 195 Tagen zum ersten Mal. Die Lebenserwartung liegt über zehn '
          'Jahre.',
  'cta': 'Kennst du die Rottnest Island?',
  'tags': ['Quokka', 'Australien', 'Beuteltier', 'Känguru', 'Natur'],
  'sources': ['Wikipedia · Quokka'],
  'image_prompts': ['A small quokka with grey-brown fur in Australian bushland, no text',
                    'A quokka eating green leaves near a shrub, no text',
                    'A group of quokkas in dense undergrowth, no text',
                    "A close-up of a quokka's face with small rounded ears, no text"]},
 {'category': 'Natur',
  'title': 'Das Schnabeltier und seine Besonderheiten',
  'hook': 'Ein Tier, das wie eine Mischung aus verschiedenen Arten wirkt.',
  'body': 'Das Schnabeltier stammt aus Australien. Es gehört zu den Kloakentieren und legt Eier. '
          'Sein Körper ist stromlinienförmig und hat braunes, wasserabweisendes Fell. Die Füße '
          'besitzen Schwimmhäute. Der Schnabel ähnelt einer Ente und fühlt sich wie Rindsleder an. '
          'Erwachsene Tiere haben keine Zähne, sondern Hornplatten. Männliche Tiere besitzen '
          'Giftsporne an den Hinterbeinen. Dieses Gift verursacht schmerzhafte Schwellungen. Die '
          'Körpertemperatur liegt bei etwa 32 Grad Celsius. Zudem besitzt das Tier zehn '
          'Geschlechtschromosomen.',
  'cta': 'Welches Merkmal des Schnabeltiers findest du am kuriosesten?',
  'tags': ['Schnabeltier', 'Australien', 'Kloakentiere', 'Biologie', 'Säugetiere'],
  'sources': ['Wikipedia · Schnabeltier'],
  'image_prompts': ['A platypus swimming in an Australian river, close up, no text',
                    'Detailed view of a platypus bill with leather-like texture, no text',
                    'A platypus showing its flat tail and brown fur, no text',
                    'Macro shot of a platypus spur on a hind leg, no text']},
 {'category': 'Natur',
  'title': 'Das Leben der Kiwis',
  'hook': 'Kiwis sind flugunfähige Vögel aus Neuseeland.',
  'body': 'Kiwis gehören zur Gattung Apteryx. Sie sind nachtaktiv und leben in den Wäldern '
          'Neuseelands. Diese Laufvögel sind zwischen 35 und 65 Zentimeter lang. Ihr braunes '
          'Gefieder wirkt wie eine Behaarung. Da ihnen der Brustbeinkamm fehlt, können sie nicht '
          'fliegen. Der lange Schnabel besitzt Nasenöffnungen an der Spitze. So können Kiwis gut '
          'riechen. Ihre Körpertemperatur liegt bei 38 Grad Celsius. Das ist niedriger als bei den '
          'meisten anderen Vögeln. Sie nutzen schrille Pfiffe zur Revierverteidigung. Diese Rufe '
          'tragen bis zu fünf Kilometer weit.',
  'cta': 'Wusstest du, dass Kiwis auch gut riechen können?',
  'tags': ['Kiwi', 'Neuseeland', 'Vögel', 'Natur', 'Laufvögel'],
  'sources': ['Wikipedia · Kiwis'],
  'image_prompts': ['A kiwi bird walking on a forest floor with moss, no text',
                    "Close up of a kiwi bird's long curved beak, no text",
                    'A kiwi bird in a dark forest habitat at night, no text',
                    'Brown feather-like plumage of a kiwi bird, no text']},
 {'category': 'Natur',
  'title': 'Der Schuhschnabel und sein besonderer Schnabel',
  'hook': 'Ein Vogel mit einem Schnabel wie ein Schuh.',
  'body': 'Der Schuhschnabel lebt in afrikanischen Sümpfen. Er gehört zur Familie der '
          'Balaenicipitidae. Sein Name kommt von der Form seines Schnabels. Dieser ist sehr tief '
          'und breit. Ein Exemplar hatte eine Schnabellänge von 24,5 cm. Der Oberschnabel hat eine '
          'hakenartige Spitze für die Beute. Der Vogel wird etwa 1,20 m hoch. Er ist ein '
          'tagaktiver Einzelgänger. Er frisst vor allem Fische wie Lungenfische oder Tilapien. Um '
          'das Gleichgewicht zu halten, stützt er sich beim Beutefang mit den Flügeln ab.',
  'cta': 'Welchen Vogel kennst du noch aus den Sümpfen?',
  'tags': ['Schuhschnabel', 'Vögel', 'Afrika', 'Sumpf', 'Tierwelt'],
  'sources': ['Wikipedia · Schuhschnabel'],
  'image_prompts': ['A shoebill stork standing in a papyrus swamp, no text',
                    "Close up of a shoebill stork's large beak, no text",
                    'A shoebill stork hunting for fish in shallow water, no text',
                    'Blue-grey feathers of a shoebill stork, no text']},
 {'category': 'Natur',
  'title': 'Das Erdferkel und seine Besonderheiten',
  'hook': 'Ein Tier, das eine eigene Ordnung der Säugetiere bildet.',
  'body': 'Das Erdferkel gehört zur Ordnung der Röhrenzähner. Diese Ordnung beinhaltet nur diese '
          'eine Art. Das Tier lebt in subsaharischen Gebieten Afrikas. Es ist nachtaktiv und lebt '
          'einzelgängerisch. Mit seiner röhrenförmigen Schnauze sucht es Insekten wie Ameisen oder '
          'Termiten im Boden. Der Körper ist kräftig mit einem aufgewölbten Rücken. Es wiegt '
          'zwischen 40 und 65 Kilogramm. Die Ohren sind lang und beweglich. Da es oft im Erdreich '
          'gräbt, ist die Lebensweise nur ungenügend untersucht.',
  'cta': 'Wusstest du, dass diese Ordnung nur eine einzige Art umfasst?',
  'tags': ['Erdferkel', 'Säugetiere', 'Afrika', 'Biologie', 'Röhrenzähner'],
  'sources': ['Wikipedia · Erdferkel'],
  'image_prompts': ['An aardvark with a long snout digging in the African soil, no text',
                    "Close up of an aardvark's large movable ears, no text",
                    'A aardvark walking through a savanna landscape at night, no text',
                    'Detailed view of aardvark claws used for digging, no text']},
 {'category': 'Natur',
  'title': 'Das Leben der Ameisenigel',
  'hook': 'Sie legen Eier, statt lebende Junge zu gebären.',
  'body': 'Ameisenigel gehören zu den Kloakentieren. Sie legen Eier. Es gibt zwei Gattungen: '
          'Kurzschnabeligel und Langschnabeligel. Die Tiere haben Stacheln auf dem Rücken. Diese '
          'Stacheln sind bis zu 6 Zentimeter lang. Ihre Körpertemperatur liegt bei 31 bis 33 Grad '
          'Celsius. Das ist niedriger als bei den meisten Säugern. Die Schnauze ist röhrenförmig. '
          'Sie besitzen keine Zähne. Stattdessen nutzen sie Hornplatten im Mund. In der Schnauze '
          'helfen Elektrorezeptoren dabei, Beutetiere zu finden. So lokalisieren sie Bewegungen im '
          'Boden.',
  'cta': 'Welches Merkmal der Ameisenigel findest du am kuriosesten?',
  'tags': ['Ameisenigel', 'Kloakentiere', 'Australien', 'Biologie', 'Säugetiere'],
  'sources': ['Wikipedia · Ameisenigel'],
  'image_prompts': ['A close-up photo of an echidna with yellow and black spines, no text',
                    'An echidna using its long tubular snout to forage in the soil, no text',
                    'A diagram showing the difference between short-beaked and long-beaked '
                    'echidnas, no text',
                    'An echidna in its natural Australian habitat, no text']},
 {'category': 'Natur',
  'title': 'Das Abwehrsystem der Bombardierkäfer',
  'hook': 'Ein Käfer mit chemischer Waffe am Hinterleibsende.',
  'body': 'Bombardierkäfer gehören zur Familie der Laufkäfer. Sie sind 5 bis 15 Millimeter lang '
          'und oft blau oder grün gefärbt. Ihr wichtigstes Merkmal ist der Explosionsapparat. Bei '
          'Gefahr mischen sie Hydrochinon und Wasserstoffperoxid mit den Enzymen Katalase und '
          'Peroxidase. In einer Explosionskammer entsteht eine heftige Reaktion. Dabei entstehen '
          'Wärme und hoher Druck. Das Ergebnis ist ein 100 Grad heißes, ätzendes Gasgemisch. Es '
          'schießt mit einem Knall aus dem Körper. Durch Reflektoren an der Spritzdüse können die '
          'Käfer das Gas sogar präzise umlenken.',
  'cta': 'Hattest du diesen Käfer schon einmal im Garten gesehen?',
  'tags': ['Bombardierkäfer', 'Insekten', 'Biologie', 'Chemie', 'Laufkäfer'],
  'sources': ['Wikipedia · Bombardierkäfer'],
  'image_prompts': ['A close-up macro shot of a colorful Bombardier beetle on forest ground, no '
                    'text',
                    "Diagram showing the internal anatomy of a beetle's explosion chamber, no text",
                    'A small beetle spraying a mist of gas from its abdomen, no text',
                    'Macro photography of a blue and red beetle under a stone, no text']},
 {'category': 'Natur',
  'title': 'Das Bauprojekt des Seidenlaubenvogels',
  'hook': 'Ein Vogel baut komplexe Lauben für die Partnerwahl.',
  'body': 'Der Seidenlaubenvogel lebt in Australien. Die Männchen bauen aufwändige Lauben, um '
          'Weibchen zu beeindrucken. Das Weibchen wählt ihren Partner nach der Qualität der Laube '
          'und dem Balztanz aus. Männchen, die sehr erfolgreich sind, verpaaren sich mit zwanzig '
          'bis dreißig Weibchen. Die Männchen beteiligen sich nicht an der Aufzucht der Jungvögel. '
          'Sie verteidigen auch kein Revier. Die Lauben liegen oft 100 Meter voneinander entfernt. '
          'Diese Vögel gelten aufgrund ihrer Intelligenz beim Bau der Lauben als sehr intelligent.',
  'cta': 'Hättest du gedacht, dass Vögel so komplexe Bauten nutzen?',
  'tags': ['Vögel', 'Australien', 'Seidenlaubenvogel', 'Natur', 'Ornithologie'],
  'sources': ['Wikipedia · Seidenlaubenvogel'],
  'image_prompts': ['A male Satin Bowerbird building a complex structure with twigs in an '
                    'Australian forest, no text',
                    'Close up of a male Satin Bowerbird with iridescent blue-black plumage, no '
                    'text',
                    'A female Satin Bowerbird with grey-green feathers on a branch, no text',
                    'An intricate bird bower decorated with objects in a shaded forest area, no '
                    'text']},
 {'category': 'Natur',
  'title': 'Das Geheimnis der Kragenechse',
  'hook': 'Ein kleiner Kragen kann eine große Wirkung haben.',
  'body': 'Die Kragenechse lebt in Australien und Neuguinea. Sie ist ein tagaktiver Baumbewohner, '
          'der sich von Insekten ernährt. Ihr bekanntestes Merkmal ist die große Halskrause. Diese '
          'Hautmembran wird durch knorpelige Stäbe gestützt. Durch Muskelkontraktion kann die '
          'Echse den Kragen aufspannen. Das lässt das Tier größer erscheinen und dient der '
          'Kommunikation. Auf dem Boden kann sie sich schnell auf den Hinterbeinen fortbewegen. '
          'Die Körperlänge erreicht bis zu 95 Zentimeter. Der Schwanz macht dabei etwa zwei '
          'Drittel der Gesamtlänge aus.',
  'cta': 'Welches Tier aus Australien fasziniert dich am meisten?',
  'tags': ['Kragenechse', 'Australien', 'Reptilien', 'Agamen', 'Fauna'],
  'sources': ['Wikipedia · Kragenechse'],
  'image_prompts': ['A frilled lizard standing on two legs in an Australian bushland, no text',
                    'Close up of a frilled lizard with its colorful neck membrane fully expanded, '
                    'no text',
                    'A frilled lizard resting on a tree branch in a tropical savanna, no text',
                    'Detailed view of the scales and skin of a Chlamydosaurus kingii, no text']},
 {'category': 'Natur',
  'title': 'Der Kakapo: Ein flugunfähiger Papagei',
  'hook': 'Dieser Vogel aus Neuseeland kann nicht fliegen.',
  'body': 'Der Kakapo ist ein nachtaktiver Pflanzenfresser aus Neuseeland. Er gehört zur '
          'Unterfamilie der Eulenpapageien. Sein Gefieder ist moosgrün mit schwarzen Streifen am '
          'Rücken. Männliche Tiere wiegen drei bis vier Kilogramm und sind bis zu 60 Zentimeter '
          'groß. Da das verstärkte Brustbein fehlt, nutzt der Vogel seine Flügel nur zum '
          'Balancieren oder Abbremsen beim Springen. Er ist ein exzellenter Kletterer und Läufer. '
          'Im Jahr 1994 gab es nur noch 47 Tiere. Ende 2026 wurden nach einer erfolgreichen '
          'Brutsaison wieder 325 Kakapos gezählt.',
  'cta': 'Kennst du schon andere flugunfähige Vögel?',
  'tags': ['Kakapo', 'Neuseeland', 'Papagei', 'Vogelkunde', 'Artenschutz'],
  'sources': ['Wikipedia · Kakapo'],
  'image_prompts': ['A moss-green Kakapo parrot sitting on a forest floor, no text',
                    "Close up of a Kakapo's face with fine feathers like an owl, no text",
                    'A large Kakapo climbing a tree trunk in a New Zealand forest, no text',
                    'A Kakapo walking through lush green ferns at night, no text']},
 {'category': 'Geschichte',
  'title': 'Eine Sirup-Welle verwüstete Boston',
  'hook': 'Im Jahr 1919 rollte eine zähflüssige Welle durch Boston.',
  'body': 'Am 15. Januar 1919 ereignete sich in Boston eine tödliche Katastrophe. Ein riesiger '
          'Stahlbehälter barst und setzte etwa 8,7 Millionen Liter Melasse frei. Die zähflüssige '
          'Masse ergoss sich als riesige Welle durch die Straßen der US-Metropole. Sie war bis zu '
          'neun Meter hoch und erreichte eine Geschwindigkeit von etwa 56 Kilometern pro Stunde. '
          'Die Melasse zerstörte Gebäude, riss Eisenbahngleise mit sich und tötete 21 Menschen. '
          'Zudem wurden rund 150 Personen verletzt. Die Aufräumarbeiten dauerten Wochen an.',
  'cta': 'Hättest du gedacht, dass Sirup so gefährlich sein kann?',
  'tags': ['Geschichte', 'Boston', 'Katastrophe', 'USA', 'Fakten'],
  'sources': ['Encyclopædia Britannica: Great Molasses Flood'],
  'image_prompts': ['Historical photograph of Boston streets in 1919 covered in dark sticky '
                    'molasses after a flood, black and white archival style, no text',
                    'A massive bursting steel storage tank leaking thick dark syrup in an '
                    'industrial city quarter in 1919, cinematic historical illustration, no text',
                    'Rescue workers navigating damaged wooden buildings and debris covered in dark '
                    'molasses in 1919 Boston, historical painting, no text',
                    'Old vintage newspaper headline visual concept depicting a molasses flood '
                    'disaster in 1919, classic vintage art style, no text']},
 {'category': 'Natur',
  'title': 'Grönlandhaie werden hunderte Jahre alt',
  'hook': 'Dieses Tier wird erst mit 150 Jahren erwachsen.',
  'body': 'Der Grönlandhai lebt in den eiskalten Tiefen des Nordatlantiks und ist das langlebigste '
          'bekannte Wirbeltier der Erde. Forscher untersuchten die Augenlinsen der Tiere mit der '
          'Radiokarbonmethode. Das Ergebnis war erstaunlich: Einzelne Exemplare erreichen ein '
          'geschätztes Alter von rund 400 Jahren. Weil sie im kalten Wasser einen extrem langsamen '
          'Stoffwechsel haben, wachsen sie pro Jahr nur etwa einen Zentimeter. Die Weibchen '
          'erreichen ihre Geschlechtsreife deshalb erst im Alter von rund 150 Jahren. Einige heute '
          'lebende Haie schwammen schon vor Jahrhunderten durch die Arktis.',
  'cta': 'Würdest du gerne mehrere Jahrhunderte lang leben?',
  'tags': ['Grönlandhai', 'Tiere', 'Biologie', 'Ozean', 'Rekord'],
  'sources': ['Science: Eye lens radiocarbon reveals longevity of the Greenland shark (Somniosus '
              'microcephalus)'],
  'image_prompts': ['A massive Greenland shark gliding slowly through dark, freezing Arctic waters '
                    'with icebergs visible above, cinematic underwater photography, no text',
                    "Macro close-up of a Greenland shark's milky, ancient eye in deep ocean "
                    'lighting, realistic marine biology detail, no text',
                    'Historical sailing ship navigating icy northern seas next to the faint '
                    'silhouette of a huge shark below the surface, no text',
                    'Underwater shot of a solitary Greenland shark swimming near the rocky '
                    'seafloor in twilight ocean depths, photorealistic, no text']},
 {'category': 'Natur',
  'title': 'Ein See fasst 20 Prozent unseres Süßwassers',
  'hook': 'Dieser See bricht gleich mehrere Naturrekorde.',
  'body': 'Mitten in Sibirien liegt der Baikalsee. Er bricht gleich mehrere Rekorde der Natur. Mit '
          'einer maximalen Tiefe von 1642 Metern ist er der tiefste See unseres Planeten. Außerdem '
          'gilt er mit einem Alter von über 25 Millionen Jahren als der älteste Süßwassersee der '
          'Erde. In seinem Becken lagern mehr als 23.000 Kubikkilometer Wasser. Das ist rund ein '
          'Fünftel aller flüssigen Süßwasserreserven der Welt. Seit 1996 gehört der See zum '
          'UNESCO-Welterbe.',
  'cta': 'Hast du schon mal von diesem riesigen See gehört?',
  'tags': ['Baikalsee', 'Natur', 'Geografie', 'Süßwasser', 'Rekorde'],
  'sources': ['UNESCO: Lake Baikal', 'Encyclopaedia Britannica: Lake Baikal'],
  'image_prompts': ['Breathtaking panoramic shot of the deep blue Lake Baikal surrounded by rugged '
                    'Siberian mountains under clear skies, cinematic lighting, no text',
                    'Crystal clear turquoise ice on the frozen surface of Lake Baikal with cracks '
                    'visible deep into the water, dramatic sunlight, no text',
                    'Aerial drone view of the immense shoreline and deep pristine waters of Lake '
                    'Baikal, cinematic photography, no text',
                    'Stunning view of the Olkhon Island cliffs rising above the clear waters of '
                    'Lake Baikal at sunset, no text']},
 {'category': 'Psychologie',
  'title': 'Erwartungen anderer verändern deine Leistung',
  'hook': 'Können fremde Erwartungen deine Intelligenz steigern?',
  'body': 'Im Jahr 1965 führten die Psychologen Robert Rosenthal und Lenore Jacobson ein berühmtes '
          'Experiment an einer Grundschule durch. Sie gaben Lehrern vor, dass bestimmte zufällig '
          'ausgewählte Kinder vor einem großen Intelligenzsprung stünden. Diese Kinder wurden in '
          'Wahrheit rein zufällig bestimmt. Nach einem Jahr machten genau diese Schüler '
          'tatsächlich deutlich größere Fortschritte im IQ-Test als ihre Mitschüler. Allein die '
          'hohe Erwartungshaltung der Lehrkräfte veränderte unbewusst ihr Verhalten und förderte '
          'die Kinder messbar. Das Phänomen heißt Rosenthal-Effekt.',
  'cta': 'Wurdest du schon einmal durch hohe Erwartungen motiviert?',
  'tags': ['Psychologie', 'RosenthalEffekt', 'Lernen', 'Erfolg', 'Experiment'],
  'sources': ['American Psychological Association: Pygmalion Effect',
              'Encyclopaedia Britannica: Rosenthal effect'],
  'image_prompts': ['A teacher in a 1960s classroom looking encouragingly at a young elementary '
                    'student raising their hand, realistic photograph, no text',
                    'A close up of an IQ test paper on a wooden desk with a vintage pencil, moody '
                    'classroom lighting, no text',
                    'An elementary school student writing thoughtfully in a notebook while a '
                    'teacher guides them in background, realistic style, no text',
                    'Abstract visualization of positive expectations forming glowing neural '
                    'pathways in a human brain, cinematic style, no text']},
 {'category': 'Natur',
  'title': 'Dieser Wald ist eigentlich nur ein einziger Baum',
  'hook': 'Dieser riesige Wald in den USA ist ein einziges Lebewesen.',
  'body': 'Im US-Bundesstaat Utah steht ein Wald, der auf den ersten Blick aus zehntausenden '
          'Bäumen besteht. In Wahrheit handelt es sich um einen einzigen Organismus namens Pando. '
          'Diese Kolonie der Amerikanischen Zitterpappel erstreckt sich über mehr als 43 Hektar. '
          'Die geschätzt 47.000 Stämme teilen sich alle dasselbe gewaltige Wurzelsystem und '
          'besitzen identische Gene. Mit einem geschätzten Gewicht von rund 6.000 Tonnen gilt '
          'Pando als eines der schwersten und größten Lebewesen unseres Planeten.',
  'cta': 'Hast du schon einmal von Pando gehört?',
  'tags': ['Pando', 'Baum', 'Wald', 'Naturwunder', 'Botanik'],
  'sources': ['Encyclopaedia Britannica: Pando', 'USDA Forest Service: Pando'],
  'image_prompts': ['Vast forest of golden quaking aspen trees under a bright blue autumn sky, '
                    'wide-angle landscape shot, no text',
                    'Close-up of interconnected tree roots spreading through the soil, '
                    'photorealistic natural lighting, no text',
                    'Aerial view looking down at a massive golden autumn forest in Utah mountains, '
                    'cinematic drone photography, no text',
                    'Dense grove of white quaking aspen trunks with golden leaves glowing in '
                    'sunlight, atmospheric nature shot, no text']}]
