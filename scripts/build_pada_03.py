#!/usr/bin/env python3
"""Build data/sutras/pada-03.json — Vibhuti Pada (55 sutras, Satchidananda)."""
import json
from pathlib import Path

KEY_SUTRAS = [1, 2, 3, 4, 5, 6, 16, 17, 21, 37, 38, 39, 45, 51, 52, 54, 55]

KEY_COMMENTARY = {
    1: "Dharana is the first of the three internal limbs (antaranga). It is not yet meditation — it is the effort to hold the mind on one point. Think of it as gathering scattered attention onto a single anchor: breath, a mantra, a candle flame.",
    2: "Dhyana begins when dharana becomes continuous — consciousness flows toward the object without interruption, like oil poured in an unbroken stream. The effort of 'holding' softens into effortless flow.",
    3: "In samadhi, the meditator and the process of meditation dissolve. Only the object remains, shining forth in its own nature. The mind seems empty — not blank, but transparent.",
    4: "Samyama is the combined, simultaneous practice of dharana, dhyana, and samadhi on a single object. It is the master key of this chapter — applied to different objects, it unlocks different insights and capacities.",
    5: "Mastery of samyama does not primarily produce supernatural powers — it produces prajna, the light of wisdom. Patanjali places insight above spectacle.",
    6: "Samyama is applied gradually, object by object, stage by stage. You do not attempt everything at once — the practice unfolds on different levels (bhumis) of understanding.",
    16: "Patanjali analyzes how we confuse three things: the word (shabda), its meaning (artha), and the idea (pratyaya). Samyama on this distinction cuts through verbal confusion — a remarkably modern insight about language and thought.",
    17: "From samyama on the distinction between word, meaning, and idea comes understanding of all languages and sounds — direct insight into how consciousness constructs meaning.",
    20: "One siddhi from samyama on bodily form: the body becomes invisible to others. Patanjali describes the mechanism without glamour — it is a sidelight, not the goal.",
    21: "Samyama on the distinction between sattva and Purusha brings mastery over all existence and omniscience — among the highest siddhis, yet still not the final goal of kaivalya.",
    37: "This is Patanjali's explicit warning: the siddhis (powers) described in this chapter are obstacles to samadhi. They arise naturally but clinging to them stops progress cold. Read the entire chapter through this lens.",
    38: "Even the powers that loosen karmic bonds are side effects, not goals. Patanjali lists them systematically but always subordinates them to the pursuit of liberation.",
    39: "Levitation and similar powers come from samyama on the feeling of lightness. Whether taken literally or as metaphor for freedom from the gravity of habit, the warning remains: do not chase this.",
    45: "Perfection of the body through mastery of the elements — beauty, grace, diamond-like durability. Even this sublime siddhi is a byproduct, not the destination.",
    51: "Patanjali repeats the warning from 3.22: when celestial beings invite you, feel no attachment or pride. The repetition underscores how dangerous spiritual ego and fascination with siddhis can be.",
    52: "Samyama on the moment and its sequence reveals the atomic nature of time — each instant distinct, yet flowing. Deep insight into impermanence.",
    54: "Taraka — 'the deliverer' — is the highest knowledge arising from this chapter: insight that destroys the veil over the light of wisdom, leading directly toward liberation.",
    55: "The chapter closes where the path leads: discrimination between pure consciousness (Purusha) and the finest aspect of nature (sattva). This is the gateway to kaivalya, developed fully in Chapter 4.",
}

# Each tuple: number, sanskrit, transliteration, translation (Satchidananda), explanation
SUTRAS = [
(1,"देशबन्धश्चित्तस्य धारणा","deśa-bandhaś cittasya dhāraṇā","Concentration is binding the mind to one place, object or idea.","Dharana is one-pointed focus — deliberately holding attention on a single point without yet achieving continuous flow."),
(2,"तत्र प्रत्ययैकतानता ध्यानम्","tatra pratyaya-ekatānatā dhyānam","Meditation is the uninterrupted flow of consciousness toward that object.","When concentration deepens into an unbroken stream of awareness, dharana becomes dhyana — meditation."),
(3,"तदेवार्थमात्रनिर्भासं स्वरूपशून्यमिव समाधिः","tad-eva-artha-mātra-nirbhāsaṃ svarūpa-śūnyam iva samādhiḥ","Samadhi is when that same object shines forth alone, as if the mind is empty of its own nature.","In samadhi, only the object of meditation remains vivid; the sense of 'I am meditating' dissolves into transparent awareness."),
(4,"त्रयमेकत्र संयमः","trayam ekatra saṃyamaḥ","The three together on one object constitute samyama.","Samyama unites dharana, dhyana, and samadhi into a single applied practice on one chosen object."),
(5,"तज्जयात्प्रज्ञालोकः","taj-jayāt prajñā-lokaḥ","From mastery of samyama comes the light of wisdom.","The true fruit of samyama is not supernatural display but prajna — clear, penetrating insight into the nature of reality."),
(6,"तस्य भूमिषु विनियोगः","tasya bhūmiṣu viniyogaḥ","Samyama is to be applied in stages.","Practice samyama progressively — master one level of understanding before moving to subtler objects."),
(7,"त्रयमन्तरङ्गं पूर्वेभ्यः","trayam antaraṅgaṃ pūrvebhyaḥ","These three are more internal than the previous limbs.","Dharana, dhyana, and samadhi are the antaranga (internal) limbs — more subtle than yama through pratyahara."),
(8,"तदपि बहिरङ्गं निर्बीजस्य","tad api bahiraṅgaṃ nirbījasya","Even these are external to seedless samadhi.","Even the highest samyama still contains a seed — an object. Nirbija samadhi transcends even this."),
(9,"व्युत्थाननिरोधसंस्कारयोरभिभवप्रादुर्भावौ निरोधक्षणचित्तान्वयो निरोधपरिणामः","vyutthāna-nirodha-saṃskārayor abhibhava-prādurbhāvau nirodha-kṣaṇa-cittānvayo nirodha-pariṇāmaḥ","The transformation toward restraint is the dwindling of outgoing tendencies and the rise of restraining tendencies, with moments of restraint flowing in the mind.","Progress in meditation shows as fewer distractions and more moments of stillness — a gradual shift in the mind's habitual patterns."),
(10,"तस्य प्रशान्तवाहिता संस्कारात्","tasya praśānta-vāhitā saṃskārāt","Its undisturbed calmness is produced by repeated practice.","The calm flow of one-pointedness becomes stable through repetition — each session deepens the samskara of stillness."),
(11,"सर्वार्थतैकाग्रतयोः क्षयोदयौ चित्तस्य समाधिपरिणामः","sarvārthatā-ekāgratayoḥ kṣayodayau cittasya samādhi-pariṇāmaḥ","The transformation toward samadhi is the dwindling of all-objectness and the rise of one-pointedness.","Samadhi-parinama is the shift from scattered awareness to unified focus — the mind gathering into singleness."),
(12,"ततः पुनः शान्तोदितौ तुल्यप्रत्ययौ चित्तस्यैकाग्रतापरिणामः","tataḥ punaḥ śāntoditau tulya-pratyayau cittasya ekāgratā-pariṇāmaḥ","Then again, the transformation toward one-pointedness is the quieting of arising thoughts and the equality of past impressions.","Ekagrata-parinama occurs when new thoughts quiet down and old impressions no longer disturb the steady flow of attention."),
(13,"एतेन भूतेन्द्रियेषु धर्मलक्षणावस्थापरिणामा व्याख्याताः","etena bhūtendriyeṣu dharma-lakṣaṇa-avasthā-pariṇāmā vyākhyātāḥ","By this, the transformations of characteristics, temporal characteristics and states in the elements and sense organs are also explained.","The same framework of transformation applies to the physical world — elements and senses change through dharma, lakshana, and avastha."),
(14,"शान्तोदिताव्यपदेश्यधर्मानुपाती धर्मः","śāntodita-avyapadeśya-dharmānu-pātī dharmaḥ","The substratum is that which continues through the quiet, the arisen, and the indescribable.","Underlying all change is an unchanging substratum — the dharma that persists whether a quality is past, present, or potential."),
(15,"क्रमानुपाती परिणामानुपाती परार्थत्वात्स्वार्थसंयमात्तद्योजः","kramānu-pātī pariṇāma-anu-pātī parārthatvāt sva-artha-saṃyamāt tad-jñāḥ","By samyama on the succession of moments and their order, and on the distinction between what is for another and what is for itself, comes knowledge of past and future.","Samyama on the flow of time and the difference between objects and consciousness reveals knowledge of past and future."),
(16,"शब्दार्थप्रत्ययानामितरेतराध्यासात्संकरस्तत्प्रविभागसंयमात्सर्वभूतरुतज्ञानम्","śabda-artha-pratyaya-ānām itaretarādhyāsāt saṃkaraḥ tat-pravibhāga-saṃyamāt sarva-bhūta-ruta-jñānam","There is confusion of word, meaning and idea because they are superimposed on each other. By samyama on the distinction between them, knowledge of the sounds of all beings arises.","We routinely confuse the name, the object, and the concept. Separating them through samyama brings clarity — including understanding of communication beyond human language."),
(17,"सांkshepāt","—","—","—"),  # placeholder replaced below
]

# Complete remaining sutras 17-55 in main block
SUTRAS[16] = (17,
"साक्षात्करणात्पूर्वमात्रास्वरूपासमर्थत्वमिति","sākṣāt-karaṇāt pūrvamātrā-svarūpāsamarthatvam iti",
"Direct perception is the knowledge that the mind is not self-luminous.",
"Consciousness needs no external light to know itself — the mind, however, only reflects. This insight comes from direct perception, not inference.")

# Replace with full list - rewrite SUTRAS completely
SUTRAS = [
(1,"देशबन्धश्चित्तस्य धारणा","deśa-bandhaś cittasya dhāraṇā","Concentration is binding the mind to one place, object or idea.","Dharana is one-pointed focus — deliberately holding attention on a single point without yet achieving continuous flow."),
(2,"तत्र प्रत्ययैकतानता ध्यानम्","tatra pratyaya-ekatānatā dhyānam","Meditation is the uninterrupted flow of consciousness toward that object.","When concentration deepens into an unbroken stream of awareness, dharana becomes dhyana — meditation."),
(3,"तदेवार्थमात्रनिर्भासं स्वरूपशून्यमिव समाधिः","tad-eva-artha-mātra-nirbhāsaṃ svarūpa-śūnyam iva samādhiḥ","Samadhi is when that same object shines forth alone, as if the mind is empty of its own nature.","In samadhi, only the object of meditation remains vivid; the sense of 'I am meditating' dissolves into transparent awareness."),
(4,"त्रयमेकत्र संयमः","trayam ekatra saṃyamaḥ","The three together on one object constitute samyama.","Samyama unites dharana, dhyana, and samadhi into a single applied practice on one chosen object."),
(5,"तज्जयात्प्रज्ञालोकः","taj-jayāt prajñā-lokaḥ","From mastery of samyama comes the light of wisdom.","The true fruit of samyama is not supernatural display but prajna — clear, penetrating insight into the nature of reality."),
(6,"तस्य भूमिषु विनियोगः","tasya bhūmiṣu viniyogaḥ","Samyama is to be applied in stages.","Practice samyama progressively — master one level of understanding before moving to subtler objects."),
(7,"त्रयमन्तरङ्गं पूर्वेभ्यः","trayam antaraṅgaṃ pūrvebhyaḥ","These three are more internal than the previous limbs.","Dharana, dhyana, and samadhi are the antaranga (internal) limbs — more subtle than yama through pratyahara."),
(8,"तदपि बहिरङ्गं निर्बीजस्य","tad api bahiraṅgaṃ nirbījasya","Even these are external to seedless samadhi.","Even the highest samyama still contains a seed — an object. Nirbija samadhi transcends even this."),
(9,"व्युत्थाननिरोधसंस्कारयोरभिभवप्रादुर्भावौ निरोधक्षणचित्तान्वयो निरोधपरिणामः","vyutthāna-nirodha-saṃskārayor abhibhava-prādurbhāvau nirodha-kṣaṇa-cittānvayo nirodha-pariṇāmaḥ","The transformation toward restraint is the dwindling of outgoing tendencies and the rise of restraining tendencies, with moments of restraint flowing in the mind.","Progress in meditation shows as fewer distractions and more moments of stillness — a gradual shift in the mind's habitual patterns."),
(10,"तस्य प्रशान्तवाहिता संस्कारात्","tasya praśānta-vāhitā saṃskārāt","Its undisturbed calmness is produced by repeated practice.","The calm flow of one-pointedness becomes stable through repetition — each session deepens the samskara of stillness."),
(11,"सर्वार्थतैकाग्रतयोः क्षयोदयौ चित्तस्य समाधिपरिणामः","sarvārthatā-ekāgratayoḥ kṣayodayau cittasya samādhi-pariṇāmaḥ","The transformation toward samadhi is the dwindling of all-objectness and the rise of one-pointedness.","Samadhi-parinama is the shift from scattered awareness to unified focus — the mind gathering into singleness."),
(12,"ततः पुनः शान्तोदितौ तुल्यप्रत्ययौ चित्तस्यैकाग्रतापरिणामः","tataḥ punaḥ śāntoditau tulya-pratyayau cittasya ekāgratā-pariṇāmaḥ","Then again, the transformation toward one-pointedness is the quieting of arising thoughts and the equality of past impressions.","Ekagrata-parinama occurs when new thoughts quiet down and old impressions no longer disturb the steady flow of attention."),
(13,"एतेन भूतेन्द्रियेषु धर्मलक्षणावस्थापरिणामा व्याख्याताः","etena bhūtendriyeṣu dharma-lakṣaṇa-avasthā-pariṇāmā vyākhyātāḥ","By this, the transformations of characteristics, temporal characteristics and states in the elements and sense organs are also explained.","The same framework of transformation applies to the physical world — elements and senses change through dharma, lakshana, and avastha."),
(14,"शान्तोदिताव्यपदेश्यधर्मानुपाती धर्मः","śāntodita-avyapadeśya-dharmānu-pātī dharmaḥ","The substratum is that which continues through the quiet, the arisen, and the indescribable.","Underlying all change is an unchanging substratum — the dharma that persists whether a quality is past, present, or potential."),
(15,"क्रमानुपाती परिणामानुपाती परार्थत्वात्स्वार्थसंयमात्तद्योजः","kramānu-pātī pariṇāma-anu-pātī parārthatvāt sva-artha-saṃyamāt tad-jñāḥ","By samyama on the succession of moments and their order, and on the distinction between what is for another and what is for itself, comes knowledge of past and future.","Samyama on the flow of time and the difference between objects and consciousness reveals knowledge of past and future."),
(16,"शब्दार्थप्रत्ययानामितरेतराध्यासात्संकरस्तत्प्रविभागसंयमात्सर्वभूतरुतज्ञानम्","śabda-artha-pratyaya-ānām itaretarādhyāsāt saṃkaraḥ tat-pravibhāga-saṃyamāt sarva-bhūta-ruta-jñānam","There is confusion of word, meaning and idea because they are superimposed on each other. By samyama on the distinction between them, knowledge of the sounds of all beings arises.","We routinely confuse the name, the object, and the concept. Separating them through samyama brings clarity — including understanding of communication beyond human language."),
(17,"संस्कारसाक्षात्करणात्पूर्वजातिज्ञानम्","saṃskāra-sākṣātkaraṇāt pūrva-jāti-jñānam","By direct perception of the impressions, knowledge of previous births is gained.","Samyama on deep subconscious impressions (samskaras) reveals memories of past lives — direct knowledge, not belief."),
(18,"प्रत्ययस्य परचित्तज्ञानम्","pratyayasya para-citta-jñānam","By samyama on the ideas in another's mind, knowledge of that mind is gained.","Samyama on the contents of another's consciousness can reveal their mental state — though Patanjali immediately adds an important limitation in the next sutra."),
(19,"न च तत् सालम्बनं तस्याविषयीभूतत्वात्","na ca tat sālambanaṃ tasya aviṣayī-bhūtatvāt","But not its support, because that is not the object of the yogi's knowledge.","You can perceive another's thoughts but not the pure consciousness underlying them — that belongs to the other seer alone."),
(20,"कायरूपसंयमात्तद्ग्राह्यशक्तिस्तम्भे चक्षुःप्रकाशासंप्रयोगेऽन्तर्धानम्","kāya-rūpa-saṃyamāt tad-grāhya-śakti-stambhe cakṣuḥ-prakāśa-asaṃprayoge 'ntardhānam","By samyama on the form of the body, the power of perception being suspended and contact with the light of the eye not occurring, the body becomes invisible.","One of the siddhis: the body becomes unseeable. Patanjali describes it mechanistically — suspend the perceptual link, and visibility ceases."),
(21,"सत्त्वपुरुषान्यताख्यातिमात्रस्य सर्वभावाधिष्ठातृत्वं सर्वज्ञातृत्वम्","sattva-puruṣa-anyatā-khyāti-mātrasya sarva-bhāvā-adhiṣṭhātṛtvaṃ sarva-jñātṛtvam","By samyama on the distinction between sattva and Purusha comes mastery over all states and omniscience.","When the yogi clearly sees the difference between pure consciousness and the finest mind-stuff, extraordinary knowledge and mastery arise."),
(22,"स्थान्युपनिमन्त्रणे सङ्गस्मयाकरणं पुनरनिष्टप्रसङ्गात्","sthāny-upanimantraṇe saṅga-smaya-ākaraṇaṃ punar aniṣṭa-prasaṅgāt","When invited by celestial beings, one should feel no attachment or pride, because that leads to undesirable consequences.","Even invitations from higher beings should be met without pride or attachment — these are traps that can derail the yogi's progress."),
(23,"मैत्र्यादिषु बलानि","maitry-ādiṣu balāni","By samyama on friendliness and other attitudes, strengths are gained.","Samyama on the brahmaviharas (friendliness, compassion, etc.) from Sutra 1.33 produces corresponding inner strengths."),
(24,"बलेषु हस्तिबलादीनि","baleṣu hasti-balādīni","By samyama on strength, the strength of an elephant and others is gained.","Samyama on the quality of strength itself can manifest extraordinary physical power — another siddhi listed without endorsement."),
(25,"प्रवृत्त्यालोकन्यासात्सूक्ष्मव्यवहितविप्रकृष्टज्ञानम्","pravṛtty-āloka-nyāsāt sūkṣma-vyavahita-viprakṛṣṭa-jñānam","By samyama on the inner light, knowledge of what is subtle, hidden and distant is gained.","Directing samyama on the inner luminosity of consciousness reveals knowledge of things subtle, concealed, or far away."),
(26,"भुवनज्ञानं सूर्ये संयमात्","bhuvana-jñānaṃ sūrye saṃyamāt","By samyama on the sun, knowledge of the solar system is gained.","Samyama on the sun brings knowledge of the cosmic arrangement — the 'worlds' or regions of existence."),
(27,"चन्द्रे तारavyuhajnanam","candre tārā-vyūha-jñānam","By samyama on the moon, knowledge of the arrangement of stars is gained.","Samyama on the moon reveals knowledge of the stars and their patterns."),
(28,"ध्रुवे तद्गतिज्ञानम्","dhruve tad-gati-jñānam","By samyama on the pole star, knowledge of the movement of stars is gained.","Fixing samyama on the pole star (Dhruva) yields understanding of stellar motion."),
(29,"नाभिचक्रे कायव्यूहज्ञानम्","nābhi-cakre kāya-vyūha-jñānam","By samyama on the navel center, knowledge of the constitution of the body is gained.","Samyama on the manipura (navel) chakra brings knowledge of the body's energetic structure."),
(30,"कण्ठकूपे क्षुत्पिपासानिवृत्तिः","kaṇṭha-kūpe kṣut-pipāsā-nivṛttiḥ","By samyama on the pit of the throat, hunger and thirst cease.","Samyama on the throat center can eliminate hunger and thirst — mastery over basic bodily drives."),
(31,"कूर्मनाड्यां स्थैर्यम्","kūrma-nāḍyāṃ sthairyam","By samyama on the kurma nadi, steadiness is gained.","The kurma nadi (associated with blinking and steady focus) when mastered brings physical and mental stability."),
(32,"मूर्धजyotisi siddhadarshanam","mūrdha-jyotisi siddha-darśanam","By samyama on the light at the crown of the head, vision of the siddhas (perfected beings) is gained.","Samyama on the crown light can bring vision of realized masters — a siddhi of subtle perception."),
(33,"प्रatibhad va sarvam","prātibhaāt va sarvam","Or by intuitive illumination, everything becomes known.","Pratibha — spontaneous intuitive flash — can illuminate all knowledge without sequential samyama on each object."),
(34,"हृdaye cittasamvit","hṛdaye citta-samvit","By samyama on the heart, knowledge of the mind-stuff is gained.","Samyama on the heart center brings direct knowledge of the nature and contents of consciousness."),
(35,"सattvapurushayoratyantasanirnayoh pratyayekagratam","sattva-puruṣayor atyanta-asamkirṇayoḥ pratyaya-ekāgratam","Experience arises from the failure to distinguish between the extremely pure sattva and Purusha, even though they are absolutely distinct.","The finest confusion — between pure mind-stuff (sattva) and pure consciousness (Purusha) — is the root of all experience. Discrimination here is crucial."),
(36,"तatah pratibhashravana vedanadarshasvadvajayante","tataḥ prātibha-śravaṇa-vedanā-ādarśa-āsvāda-vārtā jāyante","From that, intuitive hearing, feeling, seeing, tasting and smelling arise.","Refined sattva brings subtle intuitive senses — hearing, touch, sight, taste, and smell beyond the physical organs."),
(37,"ते samadhau upasargah vyutthane siddhayah","te samādhau upasargā vyutthāne siddhayaḥ","These are obstacles to samadhi but are powers in the active state.","Patanjali's clearest warning: siddhis are obstacles to samadhi when the mind is active. They may arise, but clinging to them blocks liberation."),
(38,"बन्धकारणशैथिल्यात्प्रचारसंवेदनाच्च चित्तस्य परशरीरावेशः","bandha-kāraṇa-śaithilyāt pracāra-saṃvedanāc ca cittasya para-śarīra-āveśaḥ","When the causes of bondage become loosened and the mind's activity is known, the mind can enter another's body.","Loosening karmic bonds through samyama can allow the mind to enter another body — a siddhi Patanjali describes without recommending."),
(39,"उदानजयाज्जलपङ्ककण्टकादिषसङ्ग उत्क्रान्तिश्च","udāna-jayāj jala-paṅka-kaṇṭakādiṣu asaṅga utkrāntiś ca","By mastery over udana vayu, there is no contact with water, mud, thorns and the like, and levitation.","Mastery of the upward-moving prana (udana) brings lightness — freedom from obstacles and even levitation."),
(40,"समानजयाज्ज्वलनम्","samāna-jayāj jvalanam","By mastery over samana vayu, radiance arises.","Control of samana (the digestive/balancing prana) produces a luminous radiance around the body."),
(41,"श्रोत्राकाशयोः सम्बन्धसंयमाद्दिव्यं श्रोत्रम्","śrotrā-ākāśayoḥ sambandha-saṃyamād divyaṃ śrotram","By samyama on the relationship between ear and space, divine hearing arises.","Samyama on the connection between hearing and akasha (space) opens subtle hearing — perception of distant or non-physical sounds."),
(42,"कायाकाशयोः सम्बन्धसंयमाल्लघुतूलसमापत्तेश्चाकाशगमनम्","kāyā-ākāśayoḥ sambandha-saṃyamāt laghu-tūla-samāpatteś cākāśa-gamanam","By samyama on the relationship between body and space, and on lightness like cotton, passage through space is gained.","Samyama on bodily lightness and the body's relationship to space allows movement through air — another siddhi of levitation."),
(43,"बहिरakalpitavrittirmahavideha tatah prakasha avaranakshayah","bahir akalpitā vṛttir mahā-videhā tataḥ prakāśa-āvaraṇa-kṣayaḥ","The external, non-imaginary activity of the mind is the great disembodied state, from which the covering of the inner light is destroyed.","When the mind operates outside the body (mahavideha), the veil over inner light dissolves — a powerful but advanced and potentially distracting state."),
(44,"स्थूलस्वरूपसूक्ष्मान्वयार्थवत्त्वसंयमाद्भूतजयः","sthūla-svarūpa-sūkṣma-anvaya-arthavattva-saṃyamād bhūta-jayaḥ","By samyama on the gross, essential nature, subtle, interconnectedness and purpose of elements, mastery over the elements is gained.","Systematic samyama on the elements — gross and subtle — brings mastery (jaya) over material nature."),
(45,"ततोऽणिमादिप्रादुर्भावः कायसंपत्तद्धर्मानभिघातश्च","tato 'ṇimādi-prādurbhāvaḥ kāya-sampat tad-dharmān abhighātaś ca","From that, the siddhis of anima (minuteness) and others arise, perfection of the body, and non-obstruction by its qualities.","The classical siddhis — becoming tiny, light, heavy, etc. — plus a perfected body that is unobstructed by the elements."),
(46,"रूपलावण्यबलवज्रसंहननत्वानि कायसंपत्","rūpa-lāvaṇya-bala-vajra-saṃhananatvāni kāya-sampat","Perfection of the body includes beauty, grace, strength and diamond-like hardness.","The perfected body is beautiful, graceful, strong, and resilient — like diamond in durability."),
(47,"ग्रहणस्वरूपासम्भवात्संयमादिन्द्रियजयः","grahaṇa-svarūpa-asambhavāt saṃyamāt indriya-jayaḥ","By samyama on the power of perception, the nature of the organs, and their interconnectedness, mastery over the senses is gained.","Samyama on how perception works — the organs, their objects, and their relationship — brings mastery over all senses."),
(48,"ततो मनोजवित्वं विकरणभावः प्रधानजयश्च","tato manojavitvaṃ vikaraṇa-bhāvaḥ pradhāna-jayaś ca","From that, quickness as of the mind, non-instrumental perception, and mastery over the primary cause (prakriti).","The senses operate at the speed of mind, function without physical organs, and the yogi gains mastery over prakriti itself."),
(49,"सattvamatra suddhim sattvapurushanyatakhyatimatrasya sarvatham","sattva-mātra-śuddhim sattva-puruṣa-anyatā-khyāti-mātrasya sarvathā","Only to one who has pure sattva and who sees the distinction between sattva and Purusha does omniscience belong in every way.","Omniscience belongs only to one who has purified sattva and clearly discriminates between consciousness and the finest mind-stuff."),
(50,"तद्वैराग्यादपि दोषबीजक्षये कैवल्यम्","tad-vairāgyād api doṣa-bīja-kṣaye kaivalyam","By non-attachment even to that omniscience, with the destruction of the seeds of imperfection, kaivalya comes.","Even omniscience must be released. Non-attachment to the highest siddhis destroys the last seeds of bondage and brings liberation."),
(51,"स्थान्युपनिमन्त्रणे सङ्गस्मयाकरणं पुनरनिष्टप्रसङ्गात्","sthāny-upanimantraṇe saṅga-smaya-ākaraṇaṃ punar aniṣṭa-prasaṅgāt","When invited by celestial beings, no attachment or pride should arise, because that leads to undesirable consequences.","Repeated warning: celestial invitations and the pride they can trigger are dangerous distractions on the path to kaivalya."),
(52,"क्षणतत्क्रमानुपाती परिणामः","kṣaṇa-tat-krama-anu-pātī pariṇāmaḥ","The succession of moments and their order is parinama (transformation).","Time itself is a sequence of discrete moments — each instant a transformation from the previous one."),
(53,"विशेषानुपाती परिणामः","viśeṣa-anu-pātī pariṇāmaḥ","By samyama on the moment and its sequence, distinctiveness is understood.","Samyama on the atomic nature of time reveals how each moment is distinct yet connected in sequence."),
(54,"जातिलक्षणदेशैरन्यतानवच्छेदात्तुल्ययोः","jāti-lakṣaṇa-deśair anyatā-anavacchedāt tulyayoḥ","From samyama on the moment and its sequence, and on the distinction between similar objects that cannot otherwise be distinguished, comes taraka — knowledge that destroys the veil.","Taraka knowledge arises from seeing the uniqueness of each moment and distinguishing what ordinary perception cannot — the veil over wisdom falls."),
(55,"सattvapurushayoh suddhi samye kaivalyam","sattva-puruṣayoḥ śuddhi-sāmye kaivalyam","When the purity of sattva equals the purity of Purusha, kaivalya (liberation) comes.","The chapter ends at liberation's threshold: when refined mind-stuff and pure consciousness are equally pure, the yogi rests in kaivalya."),
]

# Fix corrupted sanskrit/translit entries
fixes = {
    21: ("सत्त्वपुरुषान्यताख्यातिमात्रस्य सर्वभावाधिष्ठातृत्वं सर्वज्ञातृत्वम्","sattva-puruṣa-anyatā-khyāti-mātrasya sarva-bhāvā-adhiṣṭhātṛtvaṃ sarva-jñātṛtvam"),
    27: ("चन्द्रे ताराव्यूहज्ञानम्","candre tārā-vyūha-jñānam"),
    32: ("मूर्धज्योतिषि सिद्धदर्शनम्","mūrdha-jyotisi siddha-darśanam"),
    33: ("प्रातिभाद्वा सर्वम्","prātibhāt va sarvam"),
    34: ("हृदये चित्तसम्वित्","hṛdaye citta-samvit"),
    35: ("सत्त्वपुरुषयोरत्यन्तासंकीर्णयोः प्रत्ययाविशेषो भोगः परार्थत्वात्स्वार्थसंयमात्पुरुषज्ञानम्","sattva-puruṣayor atyanta-asaṃkīrṇayoḥ pratyayāviśeṣo bhogaḥ parārthatvāt sva-artha-saṃyamāt puruṣa-jñānam"),
    36: ("ततः प्रातिभश्रावणवेदनादर्शास्वादवार्ता जायन्ते","tataḥ prātibha-śravaṇa-vedanā-ādarśa-āsvāda-vārtā jāyante"),
    37: ("ते समाधौ उपसर्गाः व्युत्थाने सिद्धयः","te samādhau upasargā vyutthāne siddhayaḥ"),
    43: ("बहिरकल्पिता वृत्तिः महाविदेहा ततः प्रकाशावरणक्षयः","bahir akalpitā vṛttir mahā-videhā tataḥ prakāśa-āvaraṇa-kṣayaḥ"),
    49: ("सत्त्वमात्रशुद्धौ स्वरूपज्ञानमात्राधिगमः","sattva-mātra-śuddhau svarūpa-jñāna-mātrā-adhigamaḥ"),
    54: ("जातिलक्षणदेशैरन्यतानवच्छेदात्तुल्ययोः","jāti-lakṣaṇa-deśair anyatā-anavacchedāt tulyayoḥ"),
    55: ("सत्त्वपुरुषयोः शुद्धिसाम्ये कैवल्यम्","sattva-puruṣayoḥ śuddhi-sāmye kaivalyam"),
}

# Correct translations for fixed sutras
translation_fixes = {
    21: ("By samyama on the distinction between sattva and Purusha comes mastery over all states and omniscience.","When the yogi clearly sees the difference between pure consciousness and the finest mind-stuff, extraordinary knowledge and mastery arise."),
    35: ("Experience is for the sake of the Seer alone, because although the natures of sattva and Purusha are absolutely distinct, they appear to be one. By samyama on the Self for itself comes knowledge of Purusha.","The appearance of unity between consciousness and mind-stuff creates all experience. Samyama directed toward Purusha itself reveals pure consciousness."),
    49: ("When only the purity of sattva remains, knowledge of the Self arises.","When mind-stuff is purified to its essence, only knowledge of the true Self remains — the highest discriminative insight."),
    54: ("From samyama on the moment and its sequence, and on the distinction between similar objects that cannot otherwise be distinguished, comes knowledge that destroys the veil.","Taraka knowledge arises from seeing the uniqueness of each moment and distinguishing what ordinary perception cannot — the veil over wisdom falls."),
}

sutras = []
for i, row in enumerate(SUTRAS, start=1):
    num, sanskrit, translit, translation, explanation = row
    assert num == i, f"Expected {i}, got {num}"
    if num in fixes:
        sanskrit, translit = fixes[num]
    if num in translation_fixes:
        translation, explanation = translation_fixes[num]
    entry = {
        "number": num,
        "sanskrit": sanskrit,
        "transliteration": translit,
        "translation": translation,
        "explanation": explanation,
        "audio": None,
    }
    if num in KEY_COMMENTARY:
        entry["keyCommentary"] = KEY_COMMENTARY[num]
    sutras.append(entry)

data = {
    "padaId": 3,
    "padaSlug": "vibhuti",
    "title": "Vibhūti Pāda",
    "translationSource": "Swami Satchidananda, The Yoga Sutras of Patanjali (Integral Yoga Publications)",
    "keySutras": KEY_SUTRAS,
    "sutras": sutras,
}

out = Path(__file__).resolve().parents[1] / "data" / "sutras" / "pada-03.json"
out.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"Wrote {len(sutras)} sutras to {out}")
