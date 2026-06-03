import os
import shutil
import streamlit as st
from dotenv import load_dotenv

from classifier import classify_image
from db import init_db, save_image, get_images, update_notes

load_dotenv(override=True)
init_db()

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

st.set_page_config(page_title="Fashion Inspiration App", layout="wide")

st.title("Fashion Inspiration Library")
st.caption("Upload garment images, classify them with AI, search and add designer notes.")


uploaded_file = st.file_uploader("Upload garment image", type=["jpg", "jpeg", "png"])

if uploaded_file:
    image_path = os.path.join(UPLOAD_DIR, uploaded_file.name)

    with open(image_path, "wb") as file:
        shutil.copyfileobj(uploaded_file, file)

    st.image(image_path, width=300)

    if st.button("Classify Image"):
        with st.spinner("Classifying..."):
            data = classify_image(image_path)
            save_image(image_path, data)

        st.success("Image classified and saved.")
        st.json(data)


rows = get_images()

columns = [
    "id", "image_path", "description", "garment_type", "style", "material",
    "color_palette", "pattern", "season", "occasion", "consumer_profile",
    "trend_notes", "location_context", "designer_tags", "designer_notes"
]

items = [dict(zip(columns, row)) for row in rows]

st.divider()
st.subheader("Search and Filters")

search = st.text_input("Search description, trend notes or designer notes")

garment_types = sorted(set(item["garment_type"] for item in items if item["garment_type"]))
styles = sorted(set(item["style"] for item in items if item["style"]))
seasons = sorted(set(item["season"] for item in items if item["season"]))
occasions = sorted(set(item["occasion"] for item in items if item["occasion"]))

col1, col2, col3, col4 = st.columns(4)

with col1:
    garment_filter = st.selectbox("Garment Type", ["All"] + garment_types)

with col2:
    style_filter = st.selectbox("Style", ["All"] + styles)

with col3:
    season_filter = st.selectbox("Season", ["All"] + seasons)

with col4:
    occasion_filter = st.selectbox("Occasion", ["All"] + occasions)


def matches(item):
    text = " ".join([
        item["description"],
        item["trend_notes"],
        item["designer_tags"],
        item["designer_notes"]
    ]).lower()

    if search and search.lower() not in text:
        return False

    if garment_filter != "All" and item["garment_type"] != garment_filter:
        return False

    if style_filter != "All" and item["style"] != style_filter:
        return False

    if season_filter != "All" and item["season"] != season_filter:
        return False

    if occasion_filter != "All" and item["occasion"] != occasion_filter:
        return False

    return True


filtered_items = [item for item in items if matches(item)]

st.divider()
st.subheader("Image Library")

if not filtered_items:
    st.info("No images found.")

for item in filtered_items:
    with st.container(border=True):
        left, right = st.columns([1, 2])

        with left:
            st.image(item["image_path"], use_column_width=True)

        with right:
            st.markdown(f"### {item['garment_type']}")

            st.write(item["description"])

            st.write("**Style:**", item["style"])
            st.write("**Material:**", item["material"])
            st.write("**Colors:**", item["color_palette"])
            st.write("**Pattern:**", item["pattern"])
            st.write("**Season:**", item["season"])
            st.write("**Occasion:**", item["occasion"])
            st.write("**Consumer:**", item["consumer_profile"])
            st.write("**Trend Notes:**", item["trend_notes"])
            st.write("**Location Context:**", item["location_context"])

            tags = st.text_input(
                "Designer tags",
                value=item["designer_tags"],
                key=f"tags_{item['id']}"
            )

            notes = st.text_area(
                "Designer notes",
                value=item["designer_notes"],
                key=f"notes_{item['id']}"
            )

            if st.button("Save Notes", key=f"save_{item['id']}"):
                update_notes(item["id"], tags, notes)
                st.success("Notes saved.")