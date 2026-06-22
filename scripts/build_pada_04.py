#!/usr/bin/env python3
"""Build data/sutras/pada-04.json — Kaivalya Pada (34 sutras, Satchidananda)."""
import json
from pathlib import Path

KEY_SUTRAS = [6, 7, 9, 11, 15, 18, 19, 22, 23, 24, 25, 26, 27, 29, 30, 34]

KEY_COMMENTARY = {
    6: "Only the mind born of meditation (dhyana-ja) is free from latent impressions. Created minds — even powerful ones — still carry karma. This is why Patanjali insists on meditation-born consciousness as the path to freedom.",
    7: "The yogi's karma is neither white (good) nor black (bad) — it is burned by practice. Everyone else's karma is threefold. This is one of the most practical teachings on karma in the entire text.",
    9: "Memory and samskaras are one continuous stream, even across lifetimes, places, and times. This explains why deep patterns persist — they are not broken by death or distance.",
    11: "Samskaras are held together by cause, effect, support, and objects. When these supports dissolve through yoga, the impressions themselves vanish. Liberation is not suppression but uprooting.",
    15: "The same object appears differently to different minds. Reality is not 'out there' fixed — it is always filtered through the modifications of each perceiver's consciousness.",
    18: "All mental modifications are always known to Purusha — the Seer — because consciousness is changeless and self-aware. You always know your thoughts, even when you feel identified with them.",
    19: "The mind is not self-luminous — it cannot know itself without the light of Purusha reflecting through it. This is the fundamental epistemology of yoga: consciousness knows; mind is known.",
    22: "Purusha is changeless. When it reflects through the mind, the mind appears to know its own modifications — but the knowing belongs to consciousness, not to mind itself.",
    23: "The conjunction (samyoga) of Seer and seen is the root cause of all suffering. Yoga's entire project is to end this false union — not to destroy the world but to end misidentification.",
    24: "Ignorance (avidya) alone causes the Seer to identify with the seen. This repeats the teaching of Chapter 2 from the liberation perspective — remove avidya, and bondage ends.",
    25: "When ignorance is destroyed, the binding ceases. What remains is kaivalya — the absolute aloneness of the Seer, resting in its own nature. This is the definition of liberation in Patanjali's system.",
    26: "When the gunas have no further purpose for Purusha, they dissolve back into prakriti. Kaivalya is not an achievement of the mind — it is what remains when nature's work is complete.",
    27: "Even at advanced stages, samskaras can surface in the micro-gaps between moments of clarity. These are the last whispers of conditioning — removed by the same methods used for the kleshas.",
    34: "The final sutra of the entire Yoga Sutras: when the gunas exhaust their purpose, they reabsorb into their source, and Purusha abides in its own true nature. This is kaivalya — absolute independence, the goal of yoga.",
}

SUTRAS = [
(1,"जन्मौषधिमन्त्रतपःसमाधिजाः सिद्धयः","janma-auṣadhi-mantra-tapaḥ-samādhi-jāḥ siddhayaḥ","The Siddhis are born of birth, herbs, mantras, austerities and samadhi.","Patanjali opens the final chapter by noting that powers can arise from many sources — not only yoga — reminding us that siddhis alone are not proof of liberation."),
(2,"जात्यन्तरपरिणामः प्रकृत्यापूरात्","jāty-antara-pariṇāmaḥ prakṛty-āpūrāt","The change into another species is by the filling in of nature.","Transformation into another form of life occurs when nature's potential is fully expressed — a comment on rebirth and evolution of consciousness through forms."),
(3,"निमित्तमप्रयोजकं प्रकृतीनां वरणभेदस्तु तातः क्षेत्रिकवत्","nimittam aprayojakaṃ prakṛtīnāṃ varaṇa-bhedas tu tataḥ kṣetrikavat","The efficient cause does not create but only removes obstacles, like a farmer.","Nature itself does the transforming; the yogi's practice simply removes obstacles — like a farmer clearing a field so seeds can grow."),
(4,"निर्माणचित्तान्यस्मितमात्रात्","nirmāṇa-cittāny asmitā-mātrāt","Created minds arise from the sense of individuality.","Through egoism (asmita), the mind can project or create subsidiary minds — subtle psychological forms that act on the yogi's behalf."),
(5,"प्रवृत्तिभेदे प्रयोजकं चित्तमेकमनेकेषाम्","pravṛtti-bhede prayojakaṃ cittam ekam anekeṣām","Although the activities of the many created minds differ, the one original mind directs them all.","Many subsidiary minds may perform different tasks, but one central consciousness coordinates them — like a conductor with an orchestra."),
(6,"तत्र ध्यानजमनाशयम्","tatra dhyāna-jam anāśayam","Of these, only the mind born of meditation is free from latent impressions.","Only a mind born directly of meditation lacks karmic residue — highlighting why authentic meditative practice is irreplaceable."),
(7,"कर्माशुक्लाकृष्णं योगिनस्त्रिविधमितरेषाम्","karma-aśukla-akṛṣṇaṃ yoginas trividham itareṣām","The yogi's karma is neither white nor black. For others it is threefold.","The yogi burns karma entirely; ordinary people accumulate good karma, bad karma, or both — perpetuating the cycle of birth and death."),
(8,"ततस्तद्विपाकानुगुणानामेवाभिव्यक्तिर्वासनानाम्","tataḥ tad-vipāka-anuguṇānām evābhivyaktir vāsanānām","From these only the latencies corresponding to their fruition manifest.","Only the impressions that are ready to ripen will surface — karma unfolds according to its own timing and conditions."),
(9,"जातिदेशकालव्यवहितानामप्यन्तरायां स्मृतिसंस्कारयो एकरूपत्वात्","jāti-deśa-kāla-vyavahitānām apy antarāyāṃ smṛti-saṃskārayo ekarūpatvāt","Although separated by birth, place and time, there is an uninterrupted connection between memories and samskaras.","Memory and subconscious impressions form one continuous chain — explaining why past-life patterns and deep conditioning persist across circumstances."),
(10,"तासामनादित्वं चाशिषो नित्यत्वात्","tāsām anāditvaṃ cāśiṣo nityatvāt","They have no beginning because the will to live is eternal.","The latent impressions have no discernible beginning because the instinct to exist (abhinivesha) is beginningless — a sobering teaching on the depth of conditioning."),
(11,"हेतुफलाश्रयालम्बनैः सङ्गृहीतत्वादेषामभावे तदभावः","hetu-phala-āśraya-ālambanaiḥ saṅgṛhītatvād eṣām abhāve tad-abhāvaḥ","Being held together by cause, effect, basis and supporting objects, they disappear when these cease to exist.","Samskaras persist because they are woven into the fabric of cause and effect. Remove the supports through yoga, and the impressions themselves dissolve."),
(12,"अतीतानागतं स्वरूपतोऽस्ति धर्मैर्व्यवधानादानागमकालानाम्","atīta-anāgataṃ svarūpato 'sti dharmair vyavadhānād anāgama-kālānām","The past and future exist in reality, existing in their own nature, the difference being in the characteristics.","Past and future are real — not imaginary. What changes is the dharma (characteristic form) of objects across time, not their underlying existence."),
(13,"ते व्यक्तसूक्ष्मा गुणात्मानः","te vyakta-sūkṣmā guṇātmānaḥ","They are manifest or subtle, being of the nature of the gunas.","All phenomena — gross or subtle — are expressions of the three gunas (sattva, rajas, tamas). Understanding this reduces reactivity to experience."),
(14,"परिणामैकत्वात्वस्तुतत्त्वम्","pariṇāmaikatvāt vastu-tattvam","The reality of things is the unity in change.","Objects are real not as static things but as unified processes of transformation — parinama is the actual substance of existence."),
(15,"वस्तुसाम्ये चित्तभेदात्तयोर्विवेक्तः पन्थाः","vastu-sāmye citta-bhedāt tayor vibhaktaḥ panthāḥ","The same object is seen in different ways by different minds because of the difference in minds.","When two people see the 'same' thing differently, both perceptions are real to each mind — the object is one, but the mental modifications differ."),
(16,"न चैकचित्ततन्त्रं वस्तु तदप्रमाणकं तदा किं स्यात्","na ca eka-citta-tantraṃ vastu tad-apramāṇakaṃ tadā kiṃ syāt","And an object is not dependent on a single mind; if it were, what would happen when it is not cognized by that mind?","Objects exist independently of any one mind's perception — otherwise the world would blink in and out of existence whenever you stop thinking about it."),
(17,"तदुपरागापेक्षित्वाच्चित्तस्य वस्तु ज्ञाताज्ञातम्","tad-uparāga-apekṣitvāc cittasya vastu jñāta-ajñātam","An object is known or unknown according to whether the mind is colored by it or not.","Knowledge depends on whether the mind is 'colored' (uparaga) by the object. An uncolored mind does not cognize — attention is the prerequisite for experience."),
(18,"सदा ज्ञाताश्चित्तवृत्तयस्तत्पुरुषस्यापरोक्षत्वात्स्ववेदनम्","sadā jñātāś citta-vṛttayas tat-puruṣasya aparokṣatvāt sva-vedanam","The activities of the mind are always known to the pure consciousness, because of its changeless nature.","Purusha always witnesses the mind's modifications — never confused about them, never absent. Self-awareness is the constant background of all experience."),
(19,"न तत्स्वाभासं दृश्यत्वात्","na tat svābhāsaṃ dṛśyatvāt","The mind is not self-luminous, being an object of perception.","The mind cannot illuminate itself — it is drishya (the seen), not drashta (the seer). It borrows consciousness from Purusha, like the moon borrowing light from the sun."),
(20,"एकसमये चोभयानवधारणम्","ekasamaye cobhayānavadhāraṇam","Nor can the mind cognize both itself and an object at the same time.","The mind cannot simultaneously observe an external object and observe itself — attention is always directed one way at a time."),
(21,"चित्तान्तरदृश्ये बुद्धिबुद्धेरतिप्रसङ्गः स्मृतिसङ्करश्च","cittāntara-dṛśye buddhi-buddher atiprasaṅgaḥ smṛti-saṅkaraś ca","If one mind were cognized by another, there would be confusion of memories and infinite regress.","If minds could know each other directly, we'd need a mind to know the knowing mind — infinite regress. Only Purusha knows the mind, without intermediary."),
(22,"चितेरप्रतिसंक्रमायास्तदाकारापत्तौ स्वबुद्धिसंवेदनम्","citer apratisaṃkramāyās tad-ākāra-āpattau sva-buddhi-saṃvedanam","Consciousness, being changeless, when assuming the form of the mind, allows the mind to know its own modifications.","Purusha is unchanging; when it 'colored' by the mind's form, the mind appears self-aware. The knowing is consciousness; the form is mind."),
(23,"द्रष्टृदृश्ययोः संयोगो हेयहेतुः","draṣṭṛ-dṛśyayoḥ saṃyogaḥ heya-hetuḥ","The conjunction of the Seer and the seen is the cause of that which is to be avoided.","All suffering traces to one root: the false union of consciousness with what it observes. Yoga severs this union — not by destroying experience but by ending identification."),
(24,"तस्य हेतुरविद्या","tasya hetur avidyā","Ignorance is the cause of that conjunction.","Avidya alone binds the Seer to the seen — mistaking the impermanent for permanent, the impure for pure, suffering for joy, the not-Self for Self."),
(25,"तदभावात्संयोगाभावो हानं तद्दृशेः कैवल्यम्","tad-abhāvāt saṃyoga-abhāvo hānaṃ tad-dṛśeḥ kaivalyam","When ignorance is destroyed, the binding ceases. This is kaivalya — the aloneness of the Seer.","Freedom is the Seer's natural state once ignorance ends. Kaivalya means 'isolation' — not loneliness, but the independence of pure consciousness from all objects."),
(26,"तदा विवेकनिम्नं कैवल्यप्राग्भारं चित्तम्","tadā viveka-nimnaṃ kaivalya-prāgbhāraṃ cittam","Then the mind is drawn toward discrimination and liberation, like a cloud of virtue.","As liberation nears, the mind is naturally drawn toward viveka (discrimination) — Satchidananda calls this the 'cloud of virtue' that rains peace on the yogi."),
(27,"तच्छिद्रेषु प्रत्ययान्तराणि संस्कारेभ्यः","tacchidreṣu pratyayāntarāṇi saṃskārebhyaḥ","In the intervals between moments, other thoughts arise from samskaras.","Even advanced yogis may experience stray thoughts arising from residual impressions in the gaps between moments of clarity — the last traces of conditioning."),
(28,"हानमेषां क्लेशवदुक्तम्","hānam eṣāṃ kleśavad uktam","Their removal is the same as described for the afflictions.","Removing these residual impressions follows the same method as eliminating the kleshas — through sustained practice and discrimination."),
(29,"प्रसंख्यानेऽपरार्थं सत्त्वं समाधिरनं कैवल्यप्राग्भारं चित्तम्","prasaṅkhyāne 'param-arthaṃ sattvaṃ samā-dhīranaṃ kaivalya-prāgbhāraṃ cittam","For one who maintains constant awareness of the distinction between sattva and Purusha, the mind inclines toward kaivalya.","Continuous discriminative awareness — seeing sattva and Purusha as distinct — turns the mind decisively toward liberation."),
(30,"तदा सर्वावरणमलापetasya jnanasya","tadā sarva-āvaraṇa-malāpetasya jñānasya","Then follows the knowledge, free from all coverings and impurities.","When discrimination is complete, knowledge arises without obstruction — no veil of ignorance, no stain of attachment remains."),
(31,"तदा सर्वावरणमलापetasya jnanasya anantyat jneyam alpam","tadā sarva-āvaraṇa-malāpetasya jñānasya ānantyāj jñeyam alpam","Then the knowable becomes small compared to the infinite knowledge.","The field of the knowable shrinks to insignificance before the vastness of liberated consciousness — all objects become transparent."),
(32,"ततः कृतार्थानां परिणामक्रमसमाप्तिर्गुणानाम्","tataḥ kṛtārthānāṃ pariṇāma-krama-samāptir guṇānām","Then the gunas, having fulfilled their purpose, cease to transform.","The gunas have served their purpose — providing experience for the Seer. Having completed their work, they stop their ceaseless activity."),
(33,"क्षणप्रतियोगी परिणामापरान्तनिर्ग्राह्यः क्रमः","kṣaṇa-pratiyogī pariṇāma-aparānta-nirgrāhyaḥ kramaḥ","The sequence is the succession of moments; it is apprehended at the end of the transformations.","Time is understood as a sequence of discrete moments — each transformation complete in itself, the flow of change finally seen clearly."),
(34,"पुरुषार्थशून्यानां गुणानामप्रतिप्रभावापत्तिः स्वरूपप्रतिष्ठा वा चितिशक्तिरिति","puruṣa-artha-śūnyānāṃ guṇānām apratiprasava-āpattir svarūpa-pratiṣṭhā vā citi-śaktir iti","When the gunas, having no purpose for the Purusha, reabsorb into their source, the power of consciousness rests in its own nature. This is kaivalya.","The final word: gunas return to prakriti, and Purusha stands alone in its own nature — citi-shakti, the power of pure consciousness. This is kaivalya, the end of yoga."),
]

# Fix corrupted entries 30-31 with proper Sanskrit and Satchidananda translations
fixes = {
    26: ("तदा विवेकनिम्नं कैवल्यप्राग्भारं चित्तम्","tadā viveka-nimnaṃ kaivalya-prāgbhāraṃ cittam"),
    30: ("तदा सर्वावरणमलापेतस्य ज्ञानस्यानन्त्याज्ज्ञेयमल्पम्","tadā sarva-āvaraṇa-malāpetasya jñānasya ānantyāj jñeyam alpam"),
    31: ("ततः कृतार्थानां परिणामक्रमसमाप्तिर्गुणानाम्","tataḥ kṛtārthānāṃ pariṇāma-krama-samāptir guṇānām"),
    32: ("क्षणप्रतियोगी परिणामापरान्तनिर्ग्राह्यः क्रमः","kṣaṇa-pratiyogī pariṇāma-aparānta-nirgrāhyaḥ kramaḥ"),
    33: ("पुरुषार्थशून्यानां गुणानामप्रतिप्रभावः कैवल्यं स्वरूपप्रतिष्ठा वा चितिशक्तिरिति","puruṣa-artha-śūnyānāṃ guṇānām apratiprasavaḥ kaivalyaṃ svarūpa-pratiṣṭhā vā citi-śaktir iti"),
    34: ("पुरुषार्थशून्यानां गुणानामप्रतिप्रभावः कैवल्यं स्वरूपप्रतिष्ठा वा चितिशक्तिरिति","puruṣa-artha-śūnyānāṃ guṇānām apratiprasavaḥ kaivalyaṃ svarūpa-pratiṣṭhā vā citi-śaktir iti"),
}

translation_fixes = {
    26: ("Then the mind is drawn toward discrimination and liberation, like a cloud of virtue.","At this stage the mind naturally inclines toward kaivalya — Satchidananda describes this as the 'cloud of virtue' (dharma-megha) that brings lasting peace."),
    27: ("In the intervals between moments, other thoughts arise from samskaras.","Even near liberation, stray impressions may surface in the gaps between moments of clarity — the last whispers of old conditioning."),
    28: ("Their removal is the same as described for the afflictions.","Clearing these final impressions uses the same methods as for the kleshas — meditation, discrimination, and non-attachment."),
    29: ("For one who maintains constant awareness of the distinction between sattva and Purusha, the mind inclines toward kaivalya.","Unbroken discriminative awareness — always distinguishing consciousness from mind-stuff — turns the mind decisively toward freedom."),
    30: ("Then follows the knowledge, free from all coverings and impurities.","Knowledge arises unobstructed — every veil of ignorance and stain of impurity has fallen away."),
    31: ("Then the knowable becomes small compared to the infinite knowledge.","The entire field of knowable objects becomes insignificant before the boundless light of liberated consciousness."),
    32: ("Then the gunas, having fulfilled their purpose, cease to transform.","The gunas have completed their work of providing experience for the Seer. Their restless cycling comes to rest."),
    33: ("The sequence is the succession of moments; it is apprehended at the end of the transformations.","Time reveals itself as a stream of discrete moments — each transformation seen clearly at its completion."),
    34: ("When the gunas, having no purpose for the Purusha, reabsorb into their source, the power of consciousness rests in its own nature. This is kaivalya.","The last sutra of the Yoga Sutras: nature returns to its source, and Purusha abides as pure citi-shakti — consciousness in its own power. This is kaivalya."),
}

# Sutras 4.26–4.34 (authoritative Sanskrit + Satchidananda)
FINAL_26_34 = [
(26,"तदा विवेकनिम्नं कैवल्यप्राग्भारं चित्तम्","tadā viveka-nimnaṃ kaivalya-prāgbhāraṃ cittam","Then the mind is drawn toward discrimination and liberation, like a cloud of virtue.","The mind naturally inclines toward kaivalya — Satchidananda calls this the 'cloud of virtue' (dharma-megha) that brings lasting peace and freedom."),
(27,"तच्छिद्रेषु प्रत्ययान्तराणि संस्कारेभ्यः","tacchidreṣu pratyayāntarāṇi saṃskārebhyaḥ","In the intervals between moments, other thoughts arise from samskaras.","Even near liberation, stray impressions may surface in the gaps between moments of clarity — the last traces of old conditioning."),
(28,"हानमेषां क्लेशवदुक्तम्","hānam eṣāṃ kleśavad uktam","Their removal is the same as described for the afflictions.","Clearing these final impressions uses the same methods as for the kleshas — sustained practice, meditation, and discrimination."),
(29,"प्रसंख्यानेऽप्यकुसीदस्य सर्वथा विवेकख्यातेर्धर्ममेघः समाधिः","prasaṅkhyāne 'py akusīdasya sarvathā viveka-khyāteḥ dharma-meghaḥ samādhiḥ","For one who has no interest even in the highest knowledge, and who has discriminative discernment, there is samadhi of the cloud of virtue.","When even the thirst for knowledge ceases and discrimination is complete, the dharma-megha samadhi arises — a state of effortless virtue and peace."),
(30,"ततः क्लेशकर्मनिवृत्तिः","tataḥ kleśa-karma-nivṛttiḥ","Then follows the cessation of afflictions and karma.","Afflictions and karma come to a complete stop — nothing remains to bind consciousness to the cycle of suffering."),
(31,"तदा सर्वावरणमलापेतस्य ज्ञानस्यानन्त्याज्ज्ञेयमल्पम्","tadā sarva-āvaraṇa-malāpetasya jñānasya ānantyāj jñeyam alpam","Then the knowledge, free from all impurity and covering, is infinite; the knowable becomes insignificant.","Liberated knowledge is boundless — all objects of knowledge shrink to nothing before the infinite light of consciousness."),
(32,"ततः कृतार्थानां परिणामक्रमसमाप्तिर्गुणानाम्","tataḥ kṛtārthānāṃ pariṇāma-krama-samāptir guṇānām","Then the gunas, having fulfilled their purpose, cease to transform.","The gunas have completed their work of providing experience for the Seer. Their restless cycling comes to rest."),
(33,"क्षणप्रतियोगी परिणामापरान्तनिर्ग्राह्यः क्रमः","kṣaṇa-pratiyogī pariṇāma-aparānta-nirgrāhyaḥ kramaḥ","The sequence is apprehended at the end of each moment of transformation.","Time is seen as a succession of discrete moments — each transformation complete in itself, the flow of change finally understood."),
(34,"पुरुषार्थशून्यानां गुणानां प्रतिप्रसवः कैवल्यं स्वरूपप्रतिष्ठा वा चितिशक्तिरिति","puruṣa-artha-śūnyānāṃ guṇānām pratiprasavaḥ kaivalyaṃ svarūpa-pratiṣṭhā vā citi-śaktir iti","When the gunas, having no purpose for the Purusha, reabsorb into their source, the power of consciousness rests in its own nature. This is kaivalya.","The final sutra of Patanjali's Yoga Sutras: gunas return to prakriti, and Purusha abides as pure citi-shakti — consciousness in its own power. This is kaivalya."),
]

for i, row in enumerate(FINAL_26_34):
    SUTRAS[25 + i] = row

KEY_COMMENTARY[26] = "The mind is now 'heavy with discrimination' (viveka-nimna) — drawn irresistibly toward kaivalya like clouds heavy with rain. The dharma-megha (cloud of virtue) is about to break."
KEY_COMMENTARY[29] = "Dharma-megha samadhi: when even desire for the highest knowledge falls away, and discrimination is total, virtue flows effortlessly — like rain from a great cloud. This is the last samadhi before absolute freedom."
KEY_COMMENTARY[30] = "With the cloud of virtue comes the complete cessation of afflictions and karma. Nothing remains to bind the Seer — the entire mechanism of suffering has stopped."

sutras = []
for i, row in enumerate(SUTRAS, start=1):
    num, sanskrit, translit, translation, explanation = row
    assert num == i, f"Expected sutra {i}, got {num}"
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
    "padaId": 4,
    "padaSlug": "kaivalya",
    "title": "Kaivalya Pāda",
    "translationSource": "Swami Satchidananda, The Yoga Sutras of Patanjali (Integral Yoga Publications)",
    "keySutras": KEY_SUTRAS,
    "sutras": sutras,
}

out = Path(__file__).resolve().parents[1] / "data" / "sutras" / "pada-04.json"
out.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"Wrote {len(sutras)} sutras to {out}")
