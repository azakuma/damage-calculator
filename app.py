import streamlit as st

def custom_round_damage(value):
    whole = int(value)
    decimal = value - whole

    if decimal <= 0.25:
        return whole
    elif decimal < 0.75:
        return whole + 0.5
    else:
        return whole + 1

def calculate_damage(atk, defense, atk_roll, def_roll):
    if defense == 0 or def_roll == 0:
        return "Defense and defender dice roll must be non-zero."
    
    damage = (atk_roll / def_roll) * (atk / defense)
    damage = max(0, custom_round_damage(damage))
    return damage

st.set_page_config(page_title="Damage Calculator", page_icon="⚔️")

st.title("Damage Calculator")
st.write("Enter the values below to calculate damage.")

attacker_attack = st.number_input("Attacker Attack", min_value=0.0, value=10.0, step=1.0)
defender_defense = st.number_input("Defender Defense", min_value=0.0, value=5.0, step=1.0)
attacker_dice = st.number_input("Attacker Dice Roll", min_value=0.0, value=1.0, step=1.0)
defender_dice = st.number_input("Defender Dice Roll", min_value=0.0, value=1.0, step=1.0)

if st.button("Calculate"):
    result = calculate_damage(
        attacker_attack,
        defender_defense,
        attacker_dice,
        defender_dice
    )
    
    if isinstance(result, str):
        st.error(result)
    else:
        st.success(f"Damage: {result}")