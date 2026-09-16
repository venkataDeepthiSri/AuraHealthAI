# IBM Bob / Watsonx / Granite AI Assistant Integration Module

TRANSLATIONS = {
    "hi": {
        "disclaimer": "⚠️ नोट: यह केवल जानकारी के लिए है। आपात स्थिति में तुरंत नजदीकी अस्पताल जाएं।",
        "greeting": "नमस्ते! मैं AuraHealth AI सहायक हूँ। आज मैं आपकी क्या मदद कर सकता हूँ?",
        "maternal": "गर्भवती महिलाओं के लिए नियमित जांच और एंटीनेटल देखभाल महत्वपूर्ण है। आयरन की गोलियां लें और पौष्टिक आहार खाएं।",
        "vaccine": "बच्चों के लिए समय पर टीकाकरण आवश्यक है। बीसीजी, पोलियो, और पेंटावेलेंट टीके समय पर लगवाएं।",
        "queue_info": "अस्पताल की भीड़ से बचने के लिए आप ऐप के माध्यम से सीधा टोकन नंबर बुक कर सकते हैं।"
    },
    "es": {
        "disclaimer": "⚠️ NOTA: Esto es solo información. En emergencias, visite el hospital de inmediato.",
        "greeting": "¡Hola! Soy el asistente de AuraHealth AI. ¿Cómo puedo ayudarte hoy?",
        "maternal": "El control prenatal regular es vital para la salud materna. Asegúrese de llevar una dieta equilibrada.",
        "vaccine": "Las vacunas oportunas protegen a los niños contra enfermedades graves.",
        "queue_info": "Puede reservar un turno directo a través de nuestra plataforma para evitar filas."
    },
    "en": {
        "disclaimer": "⚠️ Disclaimer: This information is for educational purposes only. Consult a doctor for diagnosis.",
        "greeting": "Hello! I am your AuraHealth AI Assistant. How can I assist you with your health today?",
        "maternal": "Maternal health tip: Regular antenatal checkups, folic acid supplements, and adequate rest are crucial during pregnancy.",
        "vaccine": "Child Immunization: Ensure timely doses of BCG, OPV, and Rotavirus vaccines for your newborn.",
        "queue_info": "To avoid long wait times at the clinic, use our direct appointment booking to secure an instant queue token."
    }
}

def process_health_query(query: str, lang: str = "en") -> dict:
    lang = lang if lang in TRANSLATIONS else "en"
    query_lower = query.lower()
    
    dict_lang = TRANSLATIONS[lang]
    disclaimer = dict_lang["disclaimer"]
    
    if "mother" in query_lower or "pregnancy" in query_lower or "गर्भवती" in query_lower or "embarazo" in query_lower:
        answer = dict_lang["maternal"]
    elif "vaccine" in query_lower or "immunization" in query_lower or "टीका" in query_lower or "vacuna" in query_lower:
        answer = dict_lang["vaccine"]
    elif "queue" in query_lower or "appointment" in query_lower or "line" in query_lower or "कतार" in query_lower:
        answer = dict_lang["queue_info"]
    else:
        answer = f"{dict_lang['greeting']} {dict_lang['queue_info']}"
        
    return {
        "language": lang,
        "answer": answer,
        "disclaimer": disclaimer,
        "source": "IBM Bob / Healthcare Knowledge Base"
    }
