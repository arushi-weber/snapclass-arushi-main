from supabase import create_client, Client
import streamlit as st


# Separate Supabase client for each Streamlit session
def get_supabase_client() -> Client:
    if "supabase_client" not in st.session_state:
        st.session_state["supabase_client"] = create_client(
            st.secrets["SUPABASE_URL"],
            st.secrets["SUPABASE_KEY"]
        )

    return st.session_state["supabase_client"]


class SupabaseClient:
    def __getattr__(self, name):
        return getattr(get_supabase_client(), name)


supabase = SupabaseClient()


# Private server-side client for restricted database operations
def get_server_client() -> Client:
    if "server_supabase_client" not in st.session_state:
        st.session_state["server_supabase_client"] = create_client(
            st.secrets["SUPABASE_URL"],
            st.secrets["SUPABASE_SERVICE_KEY"]
        )

    return st.session_state["server_supabase_client"]