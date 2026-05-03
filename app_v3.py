import streamlit as st
import pandas as pd
from datetime import datetime, timedelta

st.set_page_config(layout="wide", page_title="MasterBeton Enterprise Fleet")

st.markdown("""
    <style>
    .stApp { background-color: #0E1117; color: #FFFFFF; }
    .stButton>button { background-color: #D4AF37; color: black; border-radius: 0px; font-weight: bold; border: none; width: 100%; height: 3.5em; text-transform: uppercase; transition: 0.3s; }
    .stButton>button:hover { background-color: #FFD700; color: black; }
    h1, h2, h3 { color: #D4AF37 !important; font-family: 'Inter', sans-serif; letter-spacing: 1px; }
    .stTextInput>div>div>input, .stNumberInput>div>div>input { background-color: #1A1C23; color: white; border: 1px solid #333; }
    [data-testid="stSidebar"] { background-color: #1A1C23; border-right: 2px solid #D4AF37; }
    .stMetric { background-color: #1A1C23; padding: 15px; border-radius: 5px; border-left: 3px solid #D4AF37; }
    .notification-card { background-color: #262730; border-left: 5px solid #FF4B4B; padding: 10px; margin-bottom: 10px; border-radius: 5px; color: #FF4B4B; font-weight: bold; }
    </style>
    """, unsafe_allow_html=True)

translations = {
    "Arabic": {
        "title": "نظام إدارة أسطول ماستر بيتون",
        "system_auth": "المصادقة على النظام",
        "enter_key": "أدخل مفتاح الوصول",
        "log_in": "تسجيل الدخول",
        "management_system": "نظام الإدارة",
        "menu_dashboard": "لوحة التحكم والتنبيهات",
        "menu_fleet": "أصول الأسطول",
        "menu_operations": "سجلات العمليات",
        "menu_billing": "الفواتير والمستندات",
        "overview": "نظرة عامة على النظام",
        "total_revenue": "إجمالي الإيرادات",
        "active_fleet": "الأسطول النشط",
        "total_volume": "الحجم الإجمالي",
        "critical_notifications": "تنبيهات حرجة",
        "no_alerts": "جميع المدفوعات والفحوصات محدثة.",
        "hub": "مركز الدار البيضاء اللوجستي",
        "fleet_management": "إدارة ملف تعريف المركبة",
        "register_asset": "تسجيل أصل جديد",
        "internal_id": "المعرف الداخلي",
        "plate_number": "رقم اللوحة",
        "vehicle_type": "نوع المركبة",
        "brand_model": "العلامة التجارية والطراز",
        "vin": "رقم الشاسيه",
        "insurance_exp": "انتهاء التأمين",
        "visite_technique": "الفحص الفني",
        "vignette_exp": "انتهاء القسيمة",
        "km_reading": "قراءة العداد (KM)",
        "engine_hours": "ساعات المحرك",
        "assigned_driver": "السائق المعين",
        "status": "الحالة العملياتية",
        "oil_change": "آخر تغيير للزيت",
        "next_service": "الخدمة التالية",
        "tire_notes": "ملاحظات الإطارات",
        "save_vehicle": "حفظ المركبة",
        "vehicle_saved": "تم تسجيل الأصل بنجاح",
        "inventory": "مخزون الأسطول الكامل",
        "log_work": "سجلات إدارة العمل",
        "log_reference": "مرجع",
        "select_truck": "اختر الشاحنة",
        "client_name": "اسم العميل",
        "volume_m3": "الحجم بالمتر المكعب",
        "rate": "السعر",
        "invoice_status": "حالة الفاتورة",
        "submit_log": "تقديم سجل العمل",
        "billing_archive": "الأرشيف المالي وخزنة المستندات",
        "client_billing": "ملخص فواتير العملاء",
        "choose_client": "اختر العميل",
        "outstanding": "المبلغ المعلق",
        "no_logs": "لا توجد سجلات متاحة",
        "upload_paperwork": "تحميل الأوراق الرسمية",
        "document_type": "نوع المستند",
        "import_file": "استيراد",
        "saved_securely": "تم الحفظ بشكل آمن",
        "imei": "رقم IMEI",
        "sim_number": "رقم بطاقة SIM",
        "validate_invoice": "المصادقة على الفاتورة",
        "pending": "قيد الانتظار",
        "validated": "تمت المصادقة",
        "approve": "موافقة",
        "reject": "رفض",
        "approved": "تمت الموافقة.",
        "rejected": "تم الرفض."
    },
    "English": {
        "title": "MasterBeton Enterprise Fleet",
        "system_auth": "SYSTEM AUTHENTICATION",
        "enter_key": "ENTER ACCESS KEY",
        "log_in": "LOG IN",
        "management_system": "MANAGEMENT SYSTEM",
        "menu_dashboard": "DASHBOARD & ALERTS",
        "menu_fleet": "FLEET ASSETS",
        "menu_operations": "OPERATIONS LOGS",
        "menu_billing": "BILLING & DOCUMENTS",
        "overview": "SYSTEM OVERVIEW",
        "total_revenue": "TOTAL REVENUE",
        "active_fleet": "ACTIVE FLEET",
        "total_volume": "TOTAL VOLUME",
        "critical_notifications": "CRITICAL NOTIFICATIONS",
        "no_alerts": "All payments and inspections are up to date.",
        "hub": "CASABLANCA LOGISTICS HUB",
        "fleet_management": "VEHICLE PROFILE MANAGEMENT",
        "register_asset": "REGISTER NEW ASSET / ADD TECHNICAL DETAILS",
        "internal_id": "Internal ID",
        "plate_number": "Plate Number",
        "vehicle_type": "Vehicle Type",
        "brand_model": "Brand & Model",
        "vin": "Chassis Number (VIN)",
        "insurance_exp": "Insurance Expiry",
        "visite_technique": "Visite Technique",
        "vignette_exp": "Vignette Expiry",
        "km_reading": "Odometer (KM)",
        "engine_hours": "Engine Hours (H)",
        "assigned_driver": "Assigned Driver",
        "status": "Operational Status",
        "oil_change": "Last Oil Change",
        "next_service": "Next Service Due",
        "tire_notes": "Tire/Battery Notes",
        "save_vehicle": "SAVE VEHICLE TO DATABASE",
        "vehicle_saved": "Asset successfully registered",
        "inventory": "FULL FLEET INVENTORY",
        "log_work": "WORK MANAGEMENT LOGS",
        "log_reference": "IB REFERENCE #",
        "select_truck": "SELECT TRUCK",
        "client_name": "CLIENT NAME",
        "volume_m3": "VOLUME M3",
        "rate": "RATE (MAD)",
        "invoice_status": "INVOICE STATUS",
        "submit_log": "SUBMIT WORK LOG",
        "billing_archive": "FINANCIAL ARCHIVE & DOCUMENT VAULT",
        "client_billing": "Client Billing Summary",
        "choose_client": "CHOOSE CLIENT",
        "outstanding": "Total Outstanding",
        "no_logs": "No logs available.",
        "upload_paperwork": "UPLOAD OFFICIAL PAPERWORK",
        "document_type": "Document Type",
        "import_file": "Import",
        "saved_securely": "saved securely.",
        "imei": "IMEI Number",
        "sim_number": "SIM Phone Number",
        "validate_invoice": "Validate Invoice",
        "pending": "Pending",
        "validated": "Validated",
        "approve": "Approve",
        "reject": "Reject",
        "approved": "Approved.",
        "rejected": "Rejected."
    },
    "French": {
        "title": "Flotte d'Entreprise MasterBeton",
        "system_auth": "AUTHENTIFICATION DU SYSTÈME",
        "enter_key": "ENTRER LA CLÉ D'ACCÈS",
        "log_in": "SE CONNECTER",
        "management_system": "SYSTÈME DE GESTION",
        "menu_dashboard": "TABLEAU DE BORD & ALERTES",
        "menu_fleet": "ACTIFS DE LA FLOTTE",
        "menu_operations": "JOURNAUX DES OPÉRATIONS",
        "menu_billing": "FACTURATION & DOCUMENTS",
        "overview": "APERÇU DU SYSTÈME",
        "total_revenue": "REVENU TOTAL",
        "active_fleet": "FLOTTE ACTIVE",
        "total_volume": "VOLUME TOTAL",
        "critical_notifications": "NOTIFICATIONS CRITIQUES",
        "no_alerts": "Tous les paiements et inspections sont à jour.",
        "hub": "CENTRE LOGISTIQUE DE CASABLANCA",
        "fleet_management": "GESTION DU PROFIL DU VÉHICULE",
        "register_asset": "ENREGISTRER UN NOUVEL ACTIF / AJOUTER LES DÉTAILS TECHNIQUES",
        "internal_id": "ID Interne",
        "plate_number": "Numéro de Plaque",
        "vehicle_type": "Type de Véhicule",
        "brand_model": "Marque & Modèle",
        "vin": "Numéro de Châssis (VIN)",
        "insurance_exp": "Expiration de l'Assurance",
        "visite_technique": "Visite Technique",
        "vignette_exp": "Expiration de la Vignette",
        "km_reading": "Odomètre (KM)",
        "engine_hours": "Heures Moteur (H)",
        "assigned_driver": "Chauffeur Attribué",
        "status": "Statut Opérationnel",
        "oil_change": "Dernière Vidange",
        "next_service": "Prochaine Révision",
        "tire_notes": "Notes Pneus/Batterie",
        "save_vehicle": "ENREGISTRER LE VÉHICULE DANS LA BASE DE DONNÉES",
        "vehicle_saved": "Actif enregistré avec succès",
        "inventory": "INVENTAIRE COMPLET DE LA FLOTTE",
        "log_work": "JOURNAUX DE GESTION DU TRAVAIL",
        "log_reference": "RÉFÉRENCE IB",
        "select_truck": "SÉLECTIONNER LE CAMION",
        "client_name": "NOM DU CLIENT",
        "volume_m3": "VOLUME M3",
        "rate": "TARIF (MAD)",
        "invoice_status": "STATUT DE LA FACTURE",
        "submit_log": "SOUMETTRE LE JOURNAL DE TRAVAIL",
        "billing_archive": "ARCHIVE FINANCIÈRE & COFFRE-FORT DE DOCUMENTS",
        "client_billing": "Résumé de Facturation Client",
        "choose_client": "CHOISIR LE CLIENT",
        "outstanding": "Total en suspens",
        "no_logs": "Aucun journal disponible.",
        "upload_paperwork": "TÉLÉCHARGER LA PAPERASSE OFFICIELLE",
        "document_type": "Type de Document",
        "import_file": "Importer",
        "saved_securely": "enregistré en toute sécurité.",
        "imei": "Numéro IMEI",
        "sim_number": "Numéro de téléphone SIM",
        "validate_invoice": "Validation de facture",
        "pending": "En attente",
        "validated": "Validé",
        "approve": "Approuver",
        "reject": "Rejeter",
        "approved": "Approuvé.",
        "rejected": "Rejeté."
    }
}

if "auth" not in st.session_state: st.session_state.auth = False
if "fleet" not in st.session_state: 
    st.session_state.fleet = pd.DataFrame(columns=[
        "Internal ID", "Plate Number", "Type", "Brand/Model", "VIN", 
        "Insurance Exp", "Visite Technique", "Vignette Exp", "KM Reading", 
        "Engine Hours", "Last Oil Change", "Next Service Due", "Driver", "Status", "IMEI", "SIM Number"
    ])
if "logs" not in st.session_state: 
    st.session_state.logs = pd.DataFrame(columns=["IB_Ref", "Date", "Truck", "Client", "M3", "Rate", "Total", "Status"])

if not st.session_state.auth:
    st.title("MASTERBETON ENTERPRISE")
    col1, col2, col3 = st.columns([1,1.5,1])
    with col2:
        st.write("### SYSTEM AUTHENTICATION")
        code = st.text_input("ENTER ACCESS KEY", type="password")
        if st.button("LOG IN"):
            if code == "1234":
                st.session_state.auth = True
                st.rerun()
else:
    lang_choice = st.sidebar.selectbox("Language / Langue / اللغة", ["Arabic", "English", "French"])
    t = translations[lang_choice]
    
    st.sidebar.markdown(f"<h1 style='text-align: center;'>{t['title']}</h1>", unsafe_allow_html=True)
    menu = st.sidebar.radio(t['management_system'], 
        [t['menu_dashboard'], t['menu_fleet'], t['menu_operations'], t['menu_billing']])

    def check_notifications():
        alerts = []
        today = datetime.now().date()
        warning_window = today + timedelta(days=30)
        
        for _, truck in st.session_state.fleet.iterrows():
            if pd.to_datetime(truck["Insurance Exp"]).date() <= warning_window:
                alerts.append(f"PAYMENT REQUIRED: Insurance for {truck['Internal ID']} expires soon ({truck['Insurance Exp']})")
            if pd.to_datetime(truck["Visite Technique"]).date() <= warning_window:
                alerts.append(f"ACTION REQUIRED: Technical Visit for {truck['Internal ID']} due ({truck['Visite Technique']})")
            if pd.to_datetime(truck["Vignette Exp"]).date() <= warning_window:
                alerts.append(f"PAYMENT REQUIRED: Vignette tax for {truck['Internal ID']} due ({truck['Vignette Exp']})")
        return alerts

    if menu == t['menu_dashboard']:
        st.header(t['overview'])
        m1, m2, m3 = st.columns(3)
        m1.metric(t['total_revenue'], f"{st.session_state.logs['Total'].sum():,.2f} MAD")
        m2.metric(t['active_fleet'], len(st.session_state.fleet))
        m3.metric(t['total_volume'], f"{st.session_state.logs['M3'].sum()} m3")
        
        st.write("---")
        st.subheader(t['critical_notifications'])
        notifications = check_notifications()
        if notifications:
            for note in notifications:
                st.markdown(f"<div class='notification-card'>{note}</div>", unsafe_allow_html=True)
        else:
            st.success(t['no_alerts'])

        st.write("---")
        st.subheader(t['hub'])
        casa_map = pd.DataFrame({'lat': [33.5731], 'lon': [-7.5898]})
        st.map(casa_map, zoom=12)

    elif menu == t['menu_fleet']:
        st.header(t['fleet_management'])
        with st.expander(t['register_asset'], expanded=True):
            with st.form("heavy_fleet"):
                c1, c2, c3, c4 = st.columns(4)
                v_iid = c1.text_input(t['internal_id'])
                v_plt = c2.text_input(t['plate_number'])
                v_typ = c3.selectbox(t['vehicle_type'], ["Mixer", "Pump", "Truck", "Excavator"])
                v_brd = c4.text_input(t['brand_model'])
                
                c5, c6, c7, c8 = st.columns(4)
                v_vin = c5.text_input(t['vin'])
                v_ins = c6.date_input(t['insurance_exp'])
                v_tec = c7.date_input(t['visite_technique'])
                v_vig = c8.date_input(t['vignette_exp'])
                
                c9, c10, c11, c12 = st.columns(4)
                v_km = c9.number_input(t['km_reading'], min_value=0)
                v_hrs = c10.number_input(t['engine_hours'], min_value=0)
                v_drv = c11.text_input(t['assigned_driver'])
                v_sts = c12.selectbox(t['status'], ["Active", "Maintenance", "Breakdown"])
                
                c13, c14, c15 = st.columns(3)
                v_oil = c13.text_input(t['oil_change'])
                v_nxt = c14.text_input(t['next_service'])
                v_tir = c15.text_input(t['tire_notes'])

                c16, c17 = st.columns(2)
                v_imei = c16.text_input(t['imei'])
                v_sim = c17.text_input(t['sim_number'])
                
                if st.form_submit_button(t['save_vehicle']):
                    new_v = pd.DataFrame([[v_iid, v_plt, v_typ, v_brd, v_vin, v_ins, v_tec, v_vig, v_km, v_hrs, v_oil, v_nxt, v_drv, v_sts, v_imei, v_sim]], 
                                         columns=st.session_state.fleet.columns)
                    st.session_state.fleet = pd.concat([st.session_state.fleet, new_v], ignore_index=True)
                    st.success(f"{t['vehicle_saved']} - {v_iid}")
                    
        st.write(f"### {t['inventory']}")
        st.data_editor(st.session_state.fleet, use_container_width=True)

        st.subheader("Live Map")
        map_data = pd.DataFrame({
            'lat': [33.5731, 33.5902, 33.5891],
            'lon': [-7.5898, -7.6011, -7.5990]
        })
        st.map(map_data)

    elif menu == t['menu_operations']:
        st.header(t['log_work'])
        with st.form("log_work"):
            col1, col2, col3, col4 = st.columns(4)
            v_ib = col1.text_input(t['log_reference'])
            v_id = col2.selectbox(t['select_truck'], st.session_state.fleet["Internal ID"]) if not st.session_state.fleet.empty else col2.text_input("TRUCK ID")
            v_cl = col3.text_input(t['client_name'])
            v_m3 = col4.number_input(t['volume_m3'])
            col5, col6 = st.columns(2)
            v_rt = col5.number_input(t['rate'])
            v_st = col6.selectbox(t['invoice_status'], [t['pending'], "Invoiced", "Paid"])
            if st.form_submit_button(t['submit_log']):
                new_log = pd.DataFrame([[v_ib, datetime.now().date(), v_id, v_cl, v_m3, v_rt, v_m3*v_rt, v_st]], columns=st.session_state.logs.columns)
                st.session_state.logs = pd.concat([st.session_state.logs, new_log], ignore_index=True)
                
        st.data_editor(st.session_state.logs, use_container_width=True)

        st.subheader(t['validate_invoice'])
        colA, colB = st.columns(2)
        with colA:
            st.write(f"{t['pending']}: Log #1 - 100L Gasoil")
            if st.button(t['approve']):
                st.success(t['approved'])
        with colB:
            if st.button(t['reject']):
                st.error(t['rejected'])

    elif menu == t['menu_billing']:
        st.header(t['billing_archive'])
        t1, t2 = st.tabs([t['client_billing'], "PDF Document Vault"])
        with t1:
            if not st.session_state.logs.empty:
                client = st.selectbox(t['choose_client'], st.session_state.logs["Client"].unique())
                client_df = st.session_state.logs[st.session_state.logs["Client"] == client]
                st.metric(f"{t['outstanding']}: {client}", f"{client_df['Total'].sum():,.2f} MAD")
                st.table(client_df)
            else: 
                st.info(t['no_logs'])
        with t2:
            st.write(t['upload_paperwork'])
            up_type = st.selectbox(t['document_type'], ["Facture Client", "Assurance Scan", "PV Technique", "Contrat"])
            up_file = st.file_uploader(f"{t['import_file']} {up_type}", type="pdf")
            if up_file: 
                st.success(f"{up_type} {up_file.name} {t['saved_securely']}")