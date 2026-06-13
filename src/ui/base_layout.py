import streamlit as st



def style_background_home():

    st.markdown("""
        <style>

                .stApp {
                    background: #5865F2 !important;
                }

                .stApp div[data-testid="stColumn"]{
                    background-color:#E0E3FF !important;
                    padding:2.5rem !important;
                    border-radius: 5rem !important;
                    }
        </style>  

                """
            ,unsafe_allow_html=True)
    

def style_background_dashboard():

    st.markdown("""
        <style>

                .stApp {
                    background: #E0E3FF !important;
                }

        </style>  

                """
            ,unsafe_allow_html=True)
    

    

def style_base_layout():
# asdasd
    st.markdown("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Climate+Crisis:YEAR@1979&display=swap');
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@100..900&display=swap');

                
         /* Hide Top Bar of streamlit */
                
            # #MainMenu, footer, header {
            #     visibility: hidden;
            # }
                
            # .block-container {
            #     padding-top:1.5rem !important;    
            # }

            h1 {
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 3.5rem !important;
                line-height:1.1 !important;
                margin-bottom:0rem !important;
            }
                

            h2 {
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 2rem !important;
                line-height:0.9 !important;
                margin-bottom:0rem !important;
            }
                
            h3, h4, p {
                font-family: 'Outfit', sans-serif;    
            }
                

            button{
                border-radius: 1.5rem !important;
                background-color: #5865F2 !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                }

            button[kind="secondary"]{
                border-radius: 1.5rem !important;
                background-color: #EB459E !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                }

            button[kind="tertiary"]{
                border-radius: 1.5rem !important;
                background-color: black !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                }

            button:hover{
                transform :scale(1.05)}
              
/*======================================================================*/  
                        /*INPUT BOX STYLING */
            /* Input container */
            .stTextInput div[data-baseweb="input"] {
                background-color: white !important;
                border-radius: 1rem !important;
                border: 2px solid #5865F2 !important;
            }

            /* Actual input */
            .stTextInput input {
                background-color: white !important;
                color: #2D3142 !important;
            }

            /* Password eye button */
            .stTextInput button {
                background-color: #5865F2 !important;
                border-radius: 0.8rem !important;
            }
            
            /* Password eye button area */
            .stTextInput button {
                background-color: #5865F2 !important;
                border: none !important;
            }

            /* Remove dark block behind eye icon */
            .stTextInput div[data-baseweb="input"] > div:last-child {
                background: transparent !important;
            }
            
            .stTextInput button {
                background: transparent !important;
                color: #5865F2 !important;
                border: none !important;
            }
            /* Labels */
            .stTextInput label {
                color: #2D3142 !important;
                font-weight: 600 !important;
            }

            /* Placeholder */
            .stTextInput input::placeholder {
                color: #7A7A7A !important;
                opacity: 1 !important;
            }

            /* Input text */
            .stTextInput input {
                color: #2D3142 !important;
            }
/*======================================================================*/  
            /* For camera in student login label */
            .stCameraInput label {
                color: #2D3142 !important;
            }
            </style>  

                """
            ,unsafe_allow_html=True)