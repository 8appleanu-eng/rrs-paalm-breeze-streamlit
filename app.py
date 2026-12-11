import streamlit as st
from pathlib import Path
from datetime import date
from urllib.parse import quote
from html import escape

st.set_page_config(page_title='RRS PAALM BREEZE', page_icon='🌴', layout='wide')
BASE = Path(__file__).resolve().parent
WEBSITE = 'https://rrspaalmbreeze.com'
INSTAGRAM = 'https://www.instagram.com/rrs_paalm_breeze/'
WHATSAPP = ''  # Add your booking number with country code, digits only
st.markdown('''<style>
.stApp {background:#fff9ed;color:#123f32;}
[data-testid="stHeader"] {background:transparent;}
h1,h2,h3,p,label {color:#123f32 !important;}
.hero {background:linear-gradient(120deg,#103b2d,#24765a);padding:55px 20px;border-radius:22px;text-align:center;}
.hero h1,.hero p {color:white !important;}
.hero h1 {font-size:clamp(30px,5vw,58px);}
.hero .gold {color:#f4d58b !important;font-size:24px;}
.feature {background:#fff;border:1px solid #e5d8bc;border-radius:16px;padding:18px;min-height:125px;margin-bottom:12px;}
.stButton button,.stFormSubmitButton button {background:#176047;color:white;border-radius:10px;}
.stButton button p,.stFormSubmitButton button p {color:white !important;}
.footer {background:#123f32;padding:25px;border-radius:16px;text-align:center;color:white;}
</style>''', unsafe_allow_html=True)

def photo(name, caption=None):
    path = BASE / 'images' / name
    if path.is_file():
        st.image(str(path), caption=caption, use_container_width=True)
    else:
        pass  # Photos can be added later

st.markdown('### 🌴 RRS PAALM BREEZE')
a,b,c = st.columns(3)
a.link_button('Official Website', WEBSITE, use_container_width=True)
b.link_button('Instagram', INSTAGRAM, use_container_width=True)
c.link_button('Location', 'https://www.google.com/maps/search/?api=1&query='+quote('RRS PAALM BREEZE Veleru Andhra Pradesh'), use_container_width=True)
st.markdown('''<div class="hero"><p class="gold">YOUR PRIVATE TROPICAL ESCAPE</p><h1>Every gathering deserves good vibes.</h1><p class="gold">Relax. Refresh. Celebrate.</p><p>Veleru, Andhra Pradesh</p></div>''', unsafe_allow_html=True)
slides = [("hero.jpg", "Resort overview"), ("pool-night.jpg", "Night drone view"), ("villa.jpg", "Private villa"), ("rain-dance.jpg", "Rain dance"), ("krishna.jpg", "Krishna corner")]
if "slide" not in st.session_state:
    st.session_state.slide = 0
left, middle, right = st.columns([1, 4, 1])
if left.button("Previous"):
    st.session_state.slide = (st.session_state.slide - 1) % len(slides)
if right.button("Next"):
    st.session_state.slide = (st.session_state.slide + 1) % len(slides)
middle.caption(f"{st.session_state.slide + 1} / {len(slides)} · {slides[st.session_state.slide][1]}")
photo(*slides[st.session_state.slide])
st.markdown('[Plan your celebration](#booking-enquiry)')
st.header('Experience the Extraordinary')
st.write('Escape the everyday and celebrate with your favourite people at our private villa, surrounded by greenery.')
features = [('🏊 Swimming Pool','Relax and enjoy pool time.','pool.jpg'),('🏡 Private Villa','Two floors with five AC units.','villa.jpg'),('💦 Rain Dance','Music and rain dance under the pergola.','rain-dance.jpg'),('🌿 Green Lawn','Celebrate in a refreshing outdoor setting.','lawn.jpg'),('🎬 Outdoor Movie','Enjoy projector movie nights.','projector.jpg'),('🔥 Campfire','Spend memorable evenings together.','campfire.jpg')]
for i in range(0,len(features),2):
    for col,(title,desc,img) in zip(st.columns(2),features[i:i+2]):
        with col:
            photo(img)
            st.markdown(f'<div class="feature"><h3>{title}</h3><p>{desc}</p></div>',unsafe_allow_html=True)
st.header('Make Every Moment Special')
st.write('🎂 Birthdays • 👨‍👩‍👧‍👦 Family gatherings • 💍 Intimate weddings • 🌼 Haldi & Mehndi • 🎉 Reunions • 🌴 Weekend getaways • 🍃 Vanabhojanalu')
a,b,c=st.columns(3)
a.metric('Group capacity','30–40 guests')
b.metric('Check-in','12 PM')
c.metric('Check-out','12 PM next day')
st.header('Photo Gallery')
gallery = [("hero.jpg", "Resort overview", "Villa"), ("villa.jpg", "Private villa", "Villa"), ("bedroom.jpg", "Bedrooms", "Villa"), ("pool.jpg", "Swimming pool", "Pool"), ("pool-night.jpg", "Pool at night", "Pool"), ("rain-dance.jpg", "Rain dance", "Activities"), ("lawn.jpg", "Green lawn", "Outdoors"), ("projector.jpg", "Movie night", "Activities"), ("campfire.jpg", "Campfire", "Activities"), ("krishna.jpg", "Krishna corner", "Outdoors"), ("canal.jpg", "Polavaram canal", "Outdoors"), ("design-preview.jpg", "Design preview — illustrative, not verified as current property", "Design preview")]
category = st.radio("Explore photos", ["All", "Villa", "Pool", "Activities", "Outdoors", "Design preview"], horizontal=True)
visible = [item for item in gallery if (BASE / "images" / item[0]).is_file() and ((category == "All" and item[2] != "Design preview") or item[2] == category)]
for i in range(0, len(visible), 3):
    for col, (img, cap, _) in zip(st.columns(3), visible[i:i+3]):
        with col:
            photo(img, cap)
st.header('Booking Enquiry', anchor='booking-enquiry')
with st.form('booking'):
    name=st.text_input('Your name')
    phone=st.text_input('Mobile number')
    visit=st.date_input('Preferred date',min_value=date.today())
    guests=st.number_input('Number of guests',min_value=1,max_value=40,value=10)
    occasion=st.selectbox('Occasion',['Family gathering','Birthday','Wedding / Haldi / Mehndi','Friends outing','Weekend stay','Other'])
    notes=st.text_area('Additional requirements')
    submitted=st.form_submit_button('Prepare Booking Enquiry')
if submitted:
    if not name.strip() or not phone.strip().replace("+", "").replace(" ", "").isdigit() or len(phone.strip().replace("+", "").replace(" ", "")) not in (10, 12):
        st.warning('Please enter your name and mobile number.')
    else:
        message=f'Hello RRS PAALM BREEZE!\nName: {name}\nPhone: {phone}\nDate: {visit}\nGuests: {guests}\nOccasion: {occasion}\nRequirements: {notes}'
        st.session_state["enquiry"] = message
if "enquiry" in st.session_state:
        message = st.session_state["enquiry"]
        st.success('Your enquiry is ready. Booking is not yet confirmed.')
        st.download_button('Download enquiry', message, file_name='rrs-enquiry.txt', mime='text/plain')
        st.code(message,language=None)
        if WHATSAPP.isdigit():
            st.link_button('Send via WhatsApp',f'https://wa.me/{WHATSAPP}?text={quote(message)}')
        else:
            st.info('Copy this enquiry and send it to the resort. The owner can configure the WhatsApp number in app.py.')
st.markdown('<div class="footer">🌴 RRS PAALM BREEZE<br>Relax. Refresh. Celebrate.<br>Veleru, Andhra Pradesh</div>',unsafe_allow_html=True)
