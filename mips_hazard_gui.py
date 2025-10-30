import streamlit as st

def parse_instruction(instruction):
    instruction = instruction.strip()
    if not instruction or instruction == "END":
        return None
    parts = instruction.replace(",", "").split()
    op = parts[0]
    reads, writes = set(), None

    if op in ["add", "sub"]:
        rd, rs, rt = parts[1], parts[2], parts[3]
        reads = {rs, rt}
        writes = rd
    elif op == "lw":
        rd = parts[1]
        writes = rd
    elif op == "sw":
        rs = parts[1]
        reads = {rs}
    else:
        return None
    return {"op": op, "reads": reads, "writes": writes}

def calculate_stalls(instructions):
    stalls = 0
    prev_inst = None
    for inst in instructions:
        if not inst:
            continue
        if prev_inst and prev_inst["op"] == "lw":
            if any(r in prev_inst["writes"] for r in inst["reads"]):
                stalls += 1
        prev_inst = inst
    return stalls

st.set_page_config(page_title="MIPS Pipeline Hazard Detector", layout="centered")
st.title("🔧 MIPS Data Hazard Simulator")
st.write("Simulates **Load-Use hazards** in a 5-stage MIPS pipeline with full forwarding.")

st.markdown("""
Enter up to **6 MIPS instructions**, one per line.  
Use only `add`, `sub`, `lw`, `sw`, and end with `END`.  
Example:

""")

user_input = st.text_area("Program Input", height=200, placeholder="Type your MIPS instructions here...")

if st.button("Analyze"):
    lines = [line.strip() for line in user_input.splitlines() if line.strip()]
    if "END" in lines:
        end_index = lines.index("END")
        lines = lines[:end_index]
    else:
        st.error("Missing END instruction.")
        st.stop()

    if len(lines) > 6:
        st.warning("Only the first 6 instructions will be analyzed.")
        lines = lines[:6]

    parsed = [parse_instruction(line) for line in lines]
    stalls = calculate_stalls(parsed)
    st.success(f"**Total Stalls : {stalls}**")

    """with st.expander("View Parsed Instructions"):
        for i, p in enumerate(parsed):
            if p:
                st.write(f"**Instruction {i+1}:** {p['op']}")
                st.write(f"Reads → {p['reads']}, Writes → {p['writes']}")
                st.markdown("---")"""

