import streamlit as st
import pandas as pd

# ------------------------------------------------------------
# BLOOD DONATION RESEARCH ANALYSIS - DSA MINI PROJECT
# Dataset: 500 fictional donor records
# Algorithms: Binary Search, Linear Search and Quick Sort
# ------------------------------------------------------------

st.set_page_config(
    page_title="Blood Donation Research Analysis",
    page_icon="🩸",
    layout="wide"
)

st.markdown("""
<style>
    .main {background-color: #f6f8fb;}
    .title-box {
        background: #17324d; color: white; padding: 22px 25px;
        border-radius: 10px; margin-bottom: 18px;
    }
    .title-box h1 {color: white; margin: 0;}
    .title-box p {color: #dce8f3; margin-bottom: 0;}
</style>
""", unsafe_allow_html=True)

FIRST_NAMES = [
    "Aarav", "Aditi", "Akash", "Anaya", "Arjun", "Diya", "Ishaan",
    "Kavya", "Krishna", "Meera", "Neel", "Nisha", "Priya", "Rahul",
    "Riya", "Sahil", "Tanvi", "Varun", "Yash", "Zoya"
]
LAST_NAMES = [
    "Patel", "Shah", "Mehta", "Desai", "Joshi", "Trivedi", "Rao",
    "Sharma", "Khan", "Parikh", "Dave", "Iyer", "Verma", "Kapoor", "Modi"
]
BLOOD_GROUPS = ["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"]
CITIES = [
    "Ahmedabad", "Vadodara", "Surat", "Rajkot", "Gandhinagar",
    "Anand", "Nadiad", "Bhavnagar", "Jamnagar", "Bharuch"
]


def generate_dataset():
    """Generate 500 deterministic fictional donor records."""
    records = []
    for i in range(500):
        records.append({
            "Donor ID": 1001 + i,
            "Name": (
                FIRST_NAMES[(i * 7 + 3) % len(FIRST_NAMES)] + " " +
                LAST_NAMES[(i * 11 + 2) % len(LAST_NAMES)]
            ),
            "Age": 18 + ((i * 13 + 7) % 48),
            "Blood Group": BLOOD_GROUPS[(i * 5 + 1) % len(BLOOD_GROUPS)],
            "City": CITIES[(i * 3 + 4) % len(CITIES)],
            "Previous Donations": (i * 7 + 2) % 13
        })
    return records


# ----------------------- SEARCHING ALGORITHMS -----------------------
def binary_search_by_id(sorted_records, target_id):
    """Binary Search on records sorted by Donor ID. Returns record and comparisons."""
    low = 0
    high = len(sorted_records) - 1
    comparisons = 0

    while low <= high:
        mid = (low + high) // 2
        comparisons += 1
        current_id = sorted_records[mid]["Donor ID"]

        if current_id == target_id:
            return sorted_records[mid], comparisons
        elif current_id < target_id:
            low = mid + 1
        else:
            high = mid - 1

    return None, comparisons


def linear_search(records, field, target):
    """Return every matching record and the number of comparisons."""
    matches = []
    comparisons = 0
    target_text = str(target).strip().casefold()

    for record in records:
        comparisons += 1
        value = record[field]
        if isinstance(value, int):
            try:
                is_match = value == int(target_text)
            except ValueError:
                is_match = False
        else:
            is_match = target_text in str(value).casefold()

        if is_match:
            matches.append(record)

    return matches, comparisons


# -------------------------- QUICK SORT --------------------------
def quick_sort(records, key, ascending=True):
    """
    Quick Sort using the last element as the pivot (Lomuto partition).
    Returns a new sorted list; the input list is not modified.
    Average time: O(n log n); worst-case time: O(n^2).
    """
    items = records[:]

    def compare_values(a, b):
        if a == b:
            return 0
        if ascending:
            return -1 if a < b else 1
        return -1 if a > b else 1

    def partition(low, high):
        pivot = items[high][key]
        i = low - 1

        for j in range(low, high):
            if compare_values(items[j][key], pivot) <= 0:
                i += 1
                items[i], items[j] = items[j], items[i]

        items[i + 1], items[high] = items[high], items[i + 1]
        return i + 1

    def sort(low, high):
        if low < high:
            pivot_index = partition(low, high)
            sort(low, pivot_index - 1)
            sort(pivot_index + 1, high)

    sort(0, len(items) - 1)
    return items


# --------------------------- PAGE ----------------------------
donors = generate_dataset()

st.markdown("""
<div class="title-box">
    <h1>🩸 Blood Donation Research Analysis</h1>
    <p>Binary Search, Linear Search and Quick Sort</p>
</div>
""", unsafe_allow_html=True)

average_age = sum(d["Age"] for d in donors) / len(donors)
c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Records", len(donors))
c2.metric("Blood Groups", len(BLOOD_GROUPS))
c3.metric("Average Age", f"{average_age:.1f} years")
c4.metric("Dataset", "Fictional")

st.divider()

# Searching
st.subheader("1. Search Donors — Multiple Fields")
st.write(
    "Choose any field to search. Donor ID uses Binary Search; all other "
    "fields use Linear Search. Linear Search returns every matching record, "
    "so duplicate names, cities, ages, and blood groups are supported."
)

search_col, value_col, button_col = st.columns([1.5, 2, 1])
with search_col:
    search_field = st.selectbox(
        "Search by",
        ["Donor ID", "Name", "Age", "Blood Group", "City", "Previous Donations"]
    )
with value_col:
    if search_field == "Donor ID":
        search_value = st.text_input("Enter Donor ID", placeholder="e.g. 1025")
    elif search_field == "Age":
        search_value = st.text_input("Enter age", placeholder="e.g. 25")
    elif search_field == "Previous Donations":
        search_value = st.text_input("Enter previous donations", placeholder="e.g. 3")
    elif search_field == "Blood Group":
        search_value = st.text_input("Enter blood group", placeholder="e.g. O+")
    elif search_field == "City":
        search_value = st.text_input("Enter city", placeholder="e.g. Ahmedabad")
    else:
        search_value = st.text_input("Enter donor name", placeholder="e.g. Aarav Patel")
with button_col:
    st.write("")
    st.write("")
    search_clicked = st.button("Search", use_container_width=True)

if search_clicked:
    query = search_value.strip()
    if not query:
        st.warning("Please enter a value to search.")
    elif search_field == "Donor ID":
        try:
            target_id = int(query)
            found, comparisons = binary_search_by_id(donors, target_id)
            if found:
                st.success(f"Donor found using Binary Search in {comparisons} comparison(s).")
                st.dataframe(pd.DataFrame([found]), use_container_width=True, hide_index=True)
            else:
                st.error(f"No donor found with ID {target_id}. Comparisons: {comparisons}.")
        except ValueError:
            st.error("Donor ID must be a whole number.")
    else:
        matches, comparisons = linear_search(donors, search_field, query)
        if matches:
            st.success(
                f"Found {len(matches)} matching record(s) using Linear Search "
                f"in {comparisons} comparison(s)."
            )
            st.dataframe(pd.DataFrame(matches), use_container_width=True, hide_index=True)
        else:
            st.warning(f"No records matched '{query}'. Linear Search checked {comparisons} record(s).")

st.divider()

# Sorting
st.subheader("2. Sort Donor Records — Quick Sort")
sort_col, order_col, action_col = st.columns([2, 2, 1])
with sort_col:
    sort_field = st.selectbox(
        "Sort records by",
        ["Donor ID", "Name", "Age", "Blood Group", "City", "Previous Donations"]
    )
with order_col:
    sort_order = st.selectbox("Sort order", ["Ascending", "Descending"])
with action_col:
    st.write("")
    st.write("")
    sort_clicked = st.button("Apply Quick Sort", use_container_width=True)

if sort_clicked:
    st.session_state["sort_applied"] = True
    st.session_state["sort_field"] = sort_field
    st.session_state["sort_order"] = sort_order
    st.session_state["page_number"] = 1

if st.session_state.get("sort_applied", False):
    active_field = st.session_state["sort_field"]
    active_ascending = st.session_state["sort_order"] == "Ascending"
    displayed_records = quick_sort(donors, active_field, active_ascending)
    st.success(
        f"Sorted {len(displayed_records)} records by {active_field} "
        f"({st.session_state['sort_order']}) using Quick Sort."
    )
else:
    displayed_records = donors

st.divider()

# Dataset display with pagination
st.subheader("3. Donor Dataset — 500 Records")
page_size = 20
total_pages = (len(displayed_records) + page_size - 1) // page_size

if "page_number" not in st.session_state:
    st.session_state["page_number"] = 1

page_number = min(max(st.session_state["page_number"], 1), total_pages)
st.session_state["page_number"] = page_number
start = (page_number - 1) * page_size
end = min(start + page_size, len(displayed_records))

st.caption(f"Showing records {start + 1}–{end} of {len(displayed_records)}")
st.dataframe(
    pd.DataFrame(displayed_records[start:end]),
    use_container_width=True,
    hide_index=True
)

prev_col, page_col, next_col = st.columns([1, 2, 1])
with prev_col:
    if st.button("← Previous", disabled=page_number == 1, use_container_width=True):
        st.session_state["page_number"] = page_number - 1
        st.rerun()
with page_col:
    st.markdown(
        f"<div style='text-align:center;padding:8px'>Page {page_number} of {total_pages}</div>",
        unsafe_allow_html=True
    )
with next_col:
    if st.button("Next →", disabled=page_number == total_pages, use_container_width=True):
        st.session_state["page_number"] = page_number + 1
        st.rerun()

st.divider()

