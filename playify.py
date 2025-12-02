import streamlit as st
import requests
res=requests.get("https://www.freetogame.com/api/games?platform=pc")
game=res.json()
if "logged_in" not in st.session_state:
   st.session_state.logged_in=False
use="ram"
pas="123"
def  login():
 user=st.text_input("user")
 password=st.text_input("password")
 btn=st.button("submit")
 if btn:
  if user==use and password==pas:
   st.session_state.logged_in=True
   st.success("successful")
   st.rerun()

def main():
      search=st.text_input("seacrh",placeholder="search game..",label_visibility="collapsed")
      btn1=st.sidebar.button("logout",type='primary')
      if btn1:
        login()
        st.session_state.logged_in=False
        st.rerun()
      st.sidebar.write("Name:",use)
      st.sidebar.markdown("### FeedBack")
      st.sidebar.text_area("feed",label_visibility="collapsed")
      feed_btn=st.sidebar.button("submit")
      if feed_btn:
        st.sidebar.success("FeedBack Successful")
      if search=="":
        st.subheader("Titles of Games")
        for i in game:
            st.write(i["title"])
      else:
       for i in game:
        if search in i["title"].lower():
            with st.container(border=True):
                col1=st.columns([1,1])
                with col1[0]:
                    st.subheader(i["title"])
                    st.write(i["freetogame_profile_url"])
                    st.write(i["short_description"])
                    st.write("-",i["developer"])
                with col1[1]:
                    st.image(i["thumbnail"])
                    col2=st.columns([1.5,2,1])
                    with col2[1]:
                     st.link_button("play now",i["game_url"],type="primary")

col=st.columns([0.2,2,0.2])
with col[1]:
    if not st.session_state.logged_in:
      login()
    else:
       main()
       