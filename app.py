import streamlit as st
from seo_generator import generate_seo_content

st.set_page_config(
    page_title="Tricia AI SEO Generator",
    page_icon="🚀",
    layout="wide"
)

st.title("🚀 Tricia AI SEO Generator")

st.write(
    "Generate SEO-friendly product content "
    "for B2B overseas marketing."
)

st.caption(
    "Demo version | Local template mode | No API cost"
)

st.divider()

st.header("1. Product Information")

with st.form("seo_generator_form"):

    col1, col2 = st.columns(2)

    with col1:
        brand = st.text_input(
            "Brand Name",
            value="Demo USB"
        )

        product_name = st.text_input(
            "Product Name",
            value="USB 3.0 Flash Drive"
        )

        product_type = st.selectbox(
            "Product Type",
            ["USB Flash Drive", "Memory Card", "External Storage"]
        )

    with col2:
        target_market = st.selectbox(
            "Target Market",
            ["United States", "United Kingdom", "Germany", "Japan"]
        )

        interface = st.selectbox(
            "Interface",
            ["USB 3.0", "USB 2.0", "USB 3.1", "USB 3.2"]
        )

        capacities = st.multiselect(
            "Available Capacities",
            ["32GB", "64GB", "128GB", "256GB"],
            default=["32GB", "64GB", "128GB", "256GB"]
        )

    st.divider()

    st.header("2. SEO Settings")

    col3, col4 = st.columns(2)

    with col3:
        primary_keyword = st.text_input(
            "Primary Keyword",
            value="USB 3.0 flash drive"
        )

        secondary_keywords = st.text_input(
            "Secondary Keywords",
            value="USB flash drive, USB storage, bulk USB drives"
        )

    with col4:
        target_audience = st.selectbox(
            "Target Audience",
            [
                "B2B Buyers",
                "Importers",
                "Distributors",
                "Wholesalers",
                "Corporate Buyers"
            ]
        )

        article_length = st.selectbox(
            "Article Length",
            ["800-1,000 words", "1,000-1,500 words", "500-800 words"]
        )

    st.divider()

    st.header("3. Additional Product Information")

    product_notes = st.text_area(
        "Product Specifications / Notes",
        value=(
            "USB 3.0 flash drive for B2B buyers. "
            "Read/write speed, warranty, and certifications "
            "to be confirmed."
        ),
        height=120
    )

    submitted = st.form_submit_button(
        "Generate SEO Content",
        type="primary",
        use_container_width=True
    )


if submitted:

    product_data = {
        "brand": brand,
        "product_name": product_name,
        "product_type": product_type,
        "target_market": target_market,
        "interface": interface,
        "capacities": capacities,
        "primary_keyword": primary_keyword,
        "secondary_keywords": secondary_keywords,
        "target_audience": target_audience,
        "article_length": article_length,
        "product_notes": product_notes
    }

    try:
        result = generate_seo_content(product_data)

        st.session_state["seo_result"] = result

        st.success("SEO content generated successfully!")

    except Exception as error:
        st.error(f"Content generation failed: {error}")


if "seo_result" in st.session_state:

    result = st.session_state["seo_result"]

    st.divider()

    st.header("4. SEO Content Preview")

    st.subheader("SEO Title")
    st.write(result["seo_title"])

    st.subheader("Meta Description")
    st.write(result["meta_description"])

    st.subheader("Primary Keyword")
    st.write(result["primary_keyword"])

    st.subheader("Secondary Keywords")
    st.write(result["secondary_keywords"])

    st.divider()

    st.subheader("English SEO Article")

    st.markdown(result["article"])

    st.download_button(
        label="Download SEO Article (Markdown)",
        data=result["article"],
        file_name="demo_usb_seo_article.md",
        mime="text/markdown"
    )

    st.success("Local template generation completed. No API was used.")