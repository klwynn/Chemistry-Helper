
from drafter import *
from dataclasses import dataclass
from itertools import product
from math import gcd
import re
from bakery import assert_equal


# DATA CLASSES

@dataclass
class PracticeQuestion:
    question: str
    answers: list
    topic: str
    explanation: str


@dataclass
class State:
    page: str
    score: int
    question_number: int
    feedback: str
    practice_questions: list


# ATOMIC MASSES


ATOMIC_MASSES = {
    "H": 1.008,
    "He": 4.003,
    "Li": 6.94,
    "Be": 9.012,
    "B": 10.81,
    "C": 12.011,
    "N": 14.007,
    "O": 15.999,
    "F": 18.998,
    "Ne": 20.180,
    "Na": 22.990,
    "Mg": 24.305,
    "Al": 26.982,
    "Si": 28.085,
    "P": 30.974,
    "S": 32.06,
    "Cl": 35.45,
    "K": 39.098,
    "Ca": 40.078,
    "Fe": 55.845,
    "Cu": 63.546,
    "Zn": 65.38,
    "Br": 79.904,
    "Ag": 107.868,
    "I": 126.904,
    "Ba": 137.327,
    "Sc": 44.96,
    "Ti": 47.87,
    "V": 50.94,
    "Cr": 52.00,
    "Mn": 54.94,
    "Co": 58.93,
    "Ni": 58.69,
    "Ga": 69.72,
    "Ge": 72.63,
    "As": 74.92,
    "Se": 78.97,
    "Kr": 83.80,
    "Rb": 85.47,
    "Sr": 87.62,
    "Zr": 91.22,
    "Mo": 95.95,
    "Pd": 106.42,
    "Sn": 118.71,
    "Sb": 121.76,
    "Te": 127.60,
    "Xe": 131.29,
    "Cs": 132.91,
    "Ba": 137.33,
    "Pt": 195.08,
    "Au": 196.97,
    "Hg": 200.59,
    "Pb": 207.20,
    "U": 238.03
}


# PRACTICE QUESTIONS

def make_questions() -> list:
    """
    Creates the list of chemistry practice questions.

    Returns:
        A list of PracticeQuestion objects.
    """
    return [
        PracticeQuestion(
            "Which reactant is the limiting reactant when 2 moles of H2 react "
            "with 2 moles of O2 to produce water?",
            ["H2", "hydrogen"],
            "Limiting Reactants",
            "The balanced equation is 2H2 + O2 -> 2H2O. "
            "Two moles of H2 only require one mole of O2, so H2 runs out first."
        ),

        PracticeQuestion(
            "A reaction has a theoretical yield of 50 grams and an actual "
            "yield of 40 grams. What is the percent yield?",
            ["80", "80%", "80.0"],
            "Percent Yield",
            "Percent yield = (actual yield / theoretical yield) x 100. "
            "40 / 50 x 100 = 80%."
        ),

        PracticeQuestion(
            "A reaction releases heat into its surroundings. Is it "
            "endothermic or exothermic?",
            ["exothermic", "exo"],
            "Thermochemistry",
            "An exothermic reaction releases heat into its surroundings."
        ),

        PracticeQuestion(
            "How many moles of water are produced when 2 moles of hydrogen "
            "react completely with excess oxygen?",
            ["2", "2 moles"],
            "Stoichiometry",
            "The balanced equation is 2H2 + O2 -> 2H2O. "
            "The mole ratio of hydrogen to water is 2:2."
        ),

        PracticeQuestion(
            "What is the coefficient of oxygen when this reaction is "
            "balanced: H2 + O2 -> H2O?",
            ["1", "1.0"],
            "Balancing Equations",
            "The balanced equation is 2H2 + O2 -> 2H2O, "
            "so the coefficient of oxygen is 1."
        ),

        PracticeQuestion(
            "What is the approximate molar mass of CO2 in grams per mole?",
            ["44.01", "44", "44.0", "44.01 g/mol", "44 g/mol"],
            "Molar Mass",
            "Carbon has a molar mass of 12.01 g/mol and oxygen has "
            "a molar mass of 16.00 g/mol. 12.01 + (2 x 16.00) = 44.01 g/mol."
        ),

        PracticeQuestion(
            "How many total atoms are present in one formula unit of Ca(OH)2?",
            ["5", "5 atoms"],
            "Chemical Formulas",
            "There is 1 calcium atom, 2 oxygen atoms, and 2 hydrogen atoms, "
            "for a total of 5 atoms."
        ),

        PracticeQuestion(
            "If a reaction has a negative enthalpy change (negative delta H), "
            "does it absorb or release heat?",
            ["releases heat", "release heat", "releases", "release"],
            "Thermochemistry",
            "A negative enthalpy change indicates an exothermic reaction, "
            "meaning heat is released."
        ),

        PracticeQuestion(
            "What type of reaction occurs when two or more substances combine "
            "to form one product?",
            ["synthesis", "combination", "synthesis reaction"],
            "Reaction Types",
            "A synthesis reaction combines multiple reactants into one product."
        ),

        PracticeQuestion(
            "What is the chemical formula of the precipitate formed when "
            "silver nitrate reacts with sodium chloride?",
            ["AgCl", "silver chloride"],
            "Precipitation Reactions",
            "Silver ions and chloride ions combine to form solid silver "
            "chloride (AgCl), which is insoluble in water."
        )
    ]

# CHEMICAL FORMULA FUNCTIONS

def get_atom_counts(formula: str) -> dict:
    '''
    This function counts the number of each type of atom
    in a chemical formula, including formulas with parentheses.

    Args:
        formula (str): A chemical formula.
    Returns:
        dict: The number of each element in the formula.
    '''
    tokens = re.findall(r'[A-Z][a-z]?|\d+|[()]', formula)

    if "".join(tokens) != formula or len(tokens) == 0:
        raise ValueError("Invalid chemical formula.")

    groups = [{}]
    index = 0

    while index < len(tokens):
        token = tokens[index]

        if token == "(":
            groups.append({})
            index += 1

        elif token == ")":
            if len(groups) == 1:
                raise ValueError("Invalid parentheses.")

            group = groups.pop()
            index += 1
            multiplier = 1

            if index < len(tokens) and tokens[index].isdigit():
                multiplier = int(tokens[index])
                index += 1

            for element in group:
                groups[-1][element] = (
                    groups[-1].get(element, 0)
                    + group[element] * multiplier
                )

        elif re.fullmatch(r'[A-Z][a-z]?', token):
            element = token
            index += 1
            amount = 1

            if index < len(tokens) and tokens[index].isdigit():
                amount = int(tokens[index])
                index += 1

            groups[-1][element] = (
                groups[-1].get(element, 0) + amount
            )

        else:
            raise ValueError("Invalid chemical formula.")

    if len(groups) != 1:
        raise ValueError("Unclosed parentheses.")

    return groups[0]


def get_molar_mass(formula: str) -> float:
    '''
    This function calculates the molar mass of a chemical
    formula using the masses of its individual elements.

    Args:
        formula (str): The chemical formula.
    Returns:
        float: The molar mass in grams per mole.
    '''
    atoms = get_atom_counts(formula)
    total_mass = 0

    for element in atoms:
        if element not in ATOMIC_MASSES:
            raise ValueError(
                "Element " + element + " is not in the atomic mass list."
            )

        total_mass += ATOMIC_MASSES[element] * atoms[element]

    return total_mass


# REACTION BALANCING

def balance_reaction(reactants: str, products: str) -> str:
    '''
    This function balances a chemical equation by searching
    for whole-number coefficients.

    Args:
        reactants (str): Reactant formulas separated by spaces.
        products (str): Product formulas separated by spaces.
    Returns:
        str: The balanced chemical equation.
    '''
    reactant_list = reactants.split()
    product_list = products.split()
    formulas = reactant_list + product_list

    if len(reactant_list) == 0 or len(product_list) == 0:
        raise ValueError("Enter reactants and products.")

    if len(formulas) > 6:
        raise ValueError("Please use six or fewer substances.")

    atom_data = []

    for formula in formulas:
        atom_data.append(get_atom_counts(formula))

    elements = set()

    for atoms in atom_data:
        for element in atoms:
            elements.add(element)

    best_coefficients = None
    best_total = None

    # Search for coefficients from 1 through 8.
    for coefficients in product(range(1, 9), repeat=len(formulas)):
        balanced = True

        for element in elements:
            left_total = 0
            right_total = 0

            # Count atoms on the reactant side.
            for index in range(len(reactant_list)):
                left_total += (
                    coefficients[index]
                    * atom_data[index].get(element, 0)
                )

            # Count atoms on the product side.
            for index in range(len(product_list)):
                formula_index = index + len(reactant_list)

                right_total += (
                    coefficients[formula_index]
                    * atom_data[formula_index].get(element, 0)
                )

            if left_total != right_total:
                balanced = False

        if balanced:
            common_factor = coefficients[0]

            for coefficient in coefficients[1:]:
                common_factor = gcd(common_factor, coefficient)

            if common_factor != 1:
                continue

            total = sum(coefficients)

            if best_total is None or total < best_total:
                best_coefficients = coefficients
                best_total = total

    if best_coefficients is None:
        raise ValueError(
            "Could not balance this equation with coefficients "
            "from 1 to 8. Check the formulas or try a simpler equation."
        )

    left_side = []
    right_side = []

    for index in range(len(reactant_list)):
        coefficient = best_coefficients[index]

        if coefficient == 1:
            left_side.append(reactant_list[index])
        else:
            left_side.append(
                str(coefficient) + " " + reactant_list[index]
            )

    for index in range(len(product_list)):
        formula_index = index + len(reactant_list)
        coefficient = best_coefficients[formula_index]

        if coefficient == 1:
            right_side.append(product_list[index])
        else:
            right_side.append(
                str(coefficient) + " " + product_list[index]
            )

    return " + ".join(left_side) + " -> " + " + ".join(right_side)


# LIMITING REACTANT CALCULATOR

def calculate_limiting_reactant(
    reactants: str,
    products: str,
    mass_1: float,
    mass_2: float
) -> str:
    '''
    This function determines the limiting reactant and
    calculates the theoretical yield of the first product.

    Args:
        reactants (str): Two reactant formulas separated by spaces.
        products (str): Product formulas separated by spaces.
        mass_1 (float): Mass of the first reactant in grams.
        mass_2 (float): Mass of the second reactant in grams.
    Returns:
        str: The limiting reactant and theoretical yield.
    '''
    reactant_list = reactants.split()
    product_list = products.split()

    if len(reactant_list) != 2:
        return "Please enter exactly two reactants."

    if len(product_list) == 0:
        return "Please enter at least one product."

    if mass_1 <= 0 or mass_2 <= 0:
        return "Masses must be greater than zero."

    equation = balance_reaction(reactants, products)
    left_side, right_side = equation.split(" -> ")

    left_terms = left_side.split(" + ")
    right_terms = right_side.split(" + ")

    reactant_coefficients = {}
    product_coefficients = {}

    for term in left_terms:
        parts = term.split()

        if len(parts) == 1:
            coefficient = 1
            formula = parts[0]
        else:
            coefficient = int(parts[0])
            formula = parts[1]

        reactant_coefficients[formula] = coefficient

    for term in right_terms:
        parts = term.split()

        if len(parts) == 1:
            coefficient = 1
            formula = parts[0]
        else:
            coefficient = int(parts[0])
            formula = parts[1]

        product_coefficients[formula] = coefficient

    formula_1 = reactant_list[0]
    formula_2 = reactant_list[1]

    moles_1 = mass_1 / get_molar_mass(formula_1)
    moles_2 = mass_2 / get_molar_mass(formula_2)

    ratio_1 = moles_1 / reactant_coefficients[formula_1]
    ratio_2 = moles_2 / reactant_coefficients[formula_2]

    if ratio_1 < ratio_2:
        limiting_reactant = formula_1
        reaction_amount = ratio_1
    else:
        limiting_reactant = formula_2
        reaction_amount = ratio_2

    first_product = product_list[0]

    product_moles = (
        reaction_amount * product_coefficients[first_product]
    )

    product_mass = product_moles * get_molar_mass(first_product)

    result = "Balanced equation: " + equation
    result += "\nLimiting reactant: " + limiting_reactant
    result += "\nTheoretical yield of " + first_product + ": "
    result += str(round(product_mass, 2)) + " grams"

    return result


# PERCENT YIELD CALCULATOR

def calculate_percent_yield(actual: float, theoretical: float) -> float:
    '''
    This function calculates percent yield using actual
    and theoretical yield values.

    Args:
        actual (float): The actual yield in grams.
        theoretical (float): The theoretical yield in grams.
    Returns:
        float: The percent yield.
    '''
    if theoretical <= 0 or actual < 0:
        return -1

    return (actual / theoretical) * 100


# PRACTICE ANSWER FUNCTIONS

def normalize_answer(answer: str) -> str:
    '''
    This function standardizes an answer before checking it.

    Args:
        answer (str): The answer entered by the user.
    Returns:
        str: The standardized answer.
    '''
    answer = answer.lower()
    answer = re.sub(r'[^a-z0-9.]', '', answer)

    return answer


def check_practice_answer(answer: str, accepted_answers: list) -> bool:
    '''
    This function checks whether an answer matches
    any of the accepted answers for a question.

    Args:
        answer (str): The answer entered by the user.
        accepted_answers (list): The accepted answers.
    Returns:
        bool: True if the answer is accepted, False otherwise.
    '''
    cleaned_answer = normalize_answer(answer)

    for accepted in accepted_answers:
        if cleaned_answer == normalize_answer(accepted):
            return True

    return False


# HOMEPAGE

@route
def index(state: State) -> Page:
    '''
    This function creates the homepage and links to
    the different chemistry topics.

    Args:
        state (State): The current website state.
    Returns:
        Page: The homepage.
    '''
    return Page(state, [
        Header("Chemistry Helper"),
        "Learn important chemistry concepts through explanations, "
        "calculators, and practice questions.",
        HorizontalRule(),
        Header("Explore Chemistry"),
        Button("Stoichiometry Calculator", "stoichiometry_page"),
        Button("Limiting Reactants", "limiting_page"),
        Button("Percent Yield", "percent_yield_page"),
        Button("Endothermic and Exothermic Reactions", "energy_page"),
        Button("Practice Questions", "practice_page"),
        HorizontalRule(),
        "Choose a topic above to get started."
    ])


# STOICHIOMETRY PAGE

@route
def stoichiometry_page(state: State) -> Page:
    '''
    This function displays the reaction balancing calculator.

    Args:
        state (State): The current website state.
    Returns:
        Page: The stoichiometry calculator page.
    '''
    return Page(state, [
        Header("Stoichiometry Calculator"),
        "Balance chemical reactions and calculate molar masses.",
        HorizontalRule(),
        Header("Step 1: Enter Your Reactants"),
        "Enter each chemical formula separated by a space.",
        TextBox("reactants"),
        Header("Step 2: Enter Your Products"),
        "Enter the products of the reaction.",
        TextBox("products"),
        HorizontalRule(),
        "Example:",
        "Reactants: H2 O2",
        "Products: H2O",
        Button("Balance Reaction", "calculate_reaction"),
        Button("Back to Home", "index")
    ])


@route
def calculate_reaction(
    state: State,
    reactants: str,
    products: str
) -> Page:
    '''
    This function balances a reaction and displays the
    molar masses of the substances.

    Args:
        state (State): The current website state.
        reactants (str): Reactant formulas entered by the user.
        products (str): Product formulas entered by the user.
    Returns:
        Page: The balanced equation and molar masses.
    '''
    try:
        equation = balance_reaction(reactants, products)

        content = [
            Header("Balanced Reaction"),
            equation,
            HorizontalRule(),
            Header("Molar Masses")
        ]

        formulas = reactants.split() + products.split()

        for formula in formulas:
            mass = get_molar_mass(formula)

            content.append(
                formula + ": " + str(round(mass, 2)) + " g/mol"
            )

        content.append(Button("Try Another Reaction", "stoichiometry_page"))
        content.append(Button("Back to Home", "index"))

        return Page(state, content)

    except Exception:
        return Page(state, [
            Header("Unable to Balance Reaction"),
            "Please check your chemical formulas and try again.",
            "Separate formulas with spaces.",
            "The calculator supports up to six substances and "
            "coefficients from 1 to 8.",
            Button("Try Again", "stoichiometry_page"),
            Button("Back to Home", "index")
        ])


# LIMITING REACTANT PAGE

@route
def limiting_page(state: State) -> Page:
    '''
    This function displays the limiting reactant calculator.

    Args:
        state (State): The current website state.
    Returns:
        Page: The limiting reactant calculator page.
    '''
    return Page(state, [
        Header("Limiting Reactants"),
        "The limiting reactant is the substance that is used up first.",
        "Enter exactly two reactants and at least one product.",
        "Separate formulas with spaces.",
        HorizontalRule(),
        Header("Enter Your Reaction"),
        "Reactants:",
        TextBox("reactants"),
        "Products:",
        TextBox("products"),
        HorizontalRule(),
        Header("Enter Your Reactant Masses"),
        "Mass of first reactant (grams):",
        TextBox("mass_1"),
        "Mass of second reactant (grams):",
        TextBox("mass_2"),
        Button("Calculate Limiting Reactant", "calculate_limiting"),
        Button("Back to Home", "index")
    ])


@route
def calculate_limiting(
    state: State,
    reactants: str,
    products: str,
    mass_1: float,
    mass_2: float
) -> Page:
    '''
    This function calculates the limiting reactant and
    theoretical yield based on the entered reaction.

    Args:
        state (State): The current website state.
        reactants (str): Reactant formulas entered by the user.
        products (str): Product formulas entered by the user.
        mass_1 (float): Mass of the first reactant.
        mass_2 (float): Mass of the second reactant.
    Returns:
        Page: The calculation results.
    '''
    try:
        result = calculate_limiting_reactant(
            reactants, products, mass_1, mass_2
        )

        return Page(state, [
            Header("Calculation Results"),
            result,
            "The theoretical yield is calculated for the first product entered.",
            Button("Calculate Again", "limiting_page"),
            Button("Back to Home", "index")
        ])

    except Exception:
        return Page(state, [
            Header("Calculation Error"),
            "Please check your formulas and mass values.",
            "Make sure the reaction can be balanced.",
            Button("Try Again", "limiting_page"),
            Button("Back to Home", "index")
        ])


# PERCENT YIELD PAGE

@route
def percent_yield_page(state: State) -> Page:
    '''
    This function displays the percent yield calculator.

    Args:
        state (State): The current website state.
    Returns:
        Page: The percent yield calculator page.
    '''
    return Page(state, [
        Header("Percent Yield"),
        "Percent yield compares the amount of product actually "
        "produced to the amount that could theoretically be produced.",
        HorizontalRule(),
        Header("Percent Yield Formula"),
        "Percent Yield = (Actual Yield / Theoretical Yield) x 100",
        HorizontalRule(),
        "Actual yield (grams):",
        TextBox("actual"),
        "Theoretical yield (grams):",
        TextBox("theoretical"),
        Button("Calculate Percent Yield", "calculate_yield"),
        Button("Back to Home", "index")
    ])


@route
def calculate_yield(
    state: State,
    actual: float,
    theoretical: float
) -> Page:
    '''
    This function calculates and displays the percent yield.

    Args:
        state (State): The current website state.
        actual (float): Actual yield entered by the user.
        theoretical (float): Theoretical yield entered by the user.
    Returns:
        Page: The percent yield result.
    '''
    result = calculate_percent_yield(actual, theoretical)

    if result == -1:
        return Page(state, [
            Header("Invalid Values"),
            "The actual yield cannot be negative and the theoretical "
            "yield must be greater than zero.",
            Button("Try Again", "percent_yield_page"),
            Button("Back to Home", "index")
        ])

    return Page(state, [
        Header("Percent Yield Result"),
        "Percent yield: " + str(round(result, 2)) + "%",
        "A higher percent yield means more of the theoretical product "
        "was obtained.",
        Button("Calculate Again", "percent_yield_page"),
        Button("Back to Home", "index")
    ])


# ENERGY PAGE
def calculate_enthalpy(enthalpy: float) -> str:
    '''
    This function determines whether a reaction is
    endothermic or exothermic based on its enthalpy change.

    Args:
        enthalpy (float): The enthalpy change in kJ/mol.
    Returns:
        str: The reaction type and an explanation.
    '''
    if enthalpy < 0:
        return (
            "Exothermic Reaction: Heat is released "
            "into the surroundings. The enthalpy change is negative."
        )

    elif enthalpy > 0:
        return (
            "Endothermic Reaction: Heat is absorbed "
            "from the surroundings. The enthalpy change is positive."
        )

    else:
        return "The enthalpy change is zero. There is no net heat change."


@route
def energy_page(state: State) -> Page:
    '''
    This function displays information about endothermic
    and exothermic reactions and the enthalpy calculator.

    Args:
        state (State): The current website state.
    Returns:
        Page: The energy lesson and calculator page.
    '''
    return Page(state, [
        Header("Endothermic and Exothermic Reactions"),
        Header("Endothermic Reactions"),
        "Endothermic reactions absorb heat from their surroundings.",
        "The enthalpy change is positive (+).",
        Header("Exothermic Reactions"),
        "Exothermic reactions release heat into their surroundings.",
        "The enthalpy change is negative (-).",
        HorizontalRule(),
        Header("Enthalpy Calculator"),
        "Enter the enthalpy change of a reaction to determine "
        "whether it is endothermic or exothermic.",
        "Enthalpy change (kJ/mol):",
        TextBox("enthalpy"),
        Button("Calculate Reaction Type", "check_energy"),
        Button("Back to Home", "index")
    ])


@route
def check_energy(state: State, enthalpy: float) -> Page:
    '''
    This function determines the reaction type based on
    the enthalpy value entered by the user.

    Args:
        state (State): The current website state.
        enthalpy (float): The enthalpy change in kJ/mol.
    Returns:
        Page: The reaction classification and explanation.
    '''
    result = calculate_enthalpy(enthalpy)

    return Page(state, [
        Header("Enthalpy Calculator Results"),
        "Enthalpy change: " + str(enthalpy) + " kJ/mol",
        result,
        Button("Calculate Again", "energy_page"),
        Button("Back to Home", "index")
    ])

# PRACTICE PAGE


@route
def practice_page(state: State) -> Page:
    '''
    This function displays the current practice question.

    Args:
        state (State): The current website state.
    Returns:
        Page: The practice question page.
    '''
    if state.question_number >= len(state.practice_questions):
        return results_page(state)

    question = state.practice_questions[state.question_number]

    return Page(state, [
        Header("Practice Questions"),
        "Question " + str(state.question_number + 1) + " of "
        + str(len(state.practice_questions)),
        HorizontalRule(),
        Header(question.topic),
        question.question,
        TextBox("answer"),
        Button("Submit Answer", "check_answer"),
        Button("Back to Home", "index")
    ])


@route
def check_answer(state: State, answer: str) -> Page:
    '''
    This function checks the user's answer, updates the score,
    and provides an explanation.

    Args:
        state (State): The current website state.
        answer (str): The answer entered by the user.
    Returns:
        Page: Feedback for the submitted answer.
    '''
    question = state.practice_questions[state.question_number]
    correct = check_practice_answer(answer, question.answers)

    if correct:
        state.score = state.score + 1
        state.feedback = "Correct! " + question.explanation
    else:
        state.feedback = "Not quite. " + question.explanation

    state.question_number = state.question_number + 1

    return Page(state, [
        Header("Answer Feedback"),
        state.feedback,
        Button("Next Question", "practice_page"),
        Button("Back to Home", "index")
    ])


# RESULTS PAGE

@route
def results_page(state: State) -> Page:
    '''
    This function displays the user's final practice score.

    Args:
        state (State): The current website state.
    Returns:
        Page: The practice results page.
    '''
    total = len(state.practice_questions)

    return Page(state, [
        Header("Practice Results"),
        "You answered " + str(state.score) + " out of "
        + str(total) + " questions correctly.",
        "Percentage: " + str(round(state.score / total * 100, 1)) + "%",
        Button("Try Again", "restart_practice"),
        Button("Back to Home", "index")
    ])


@route
def restart_practice(state: State) -> Page:
    '''
    This function resets the practice score and question number.

    Args:
        state (State): The current website state.
    Returns:
        Page: The first practice question.
    '''
    state.score = 0
    state.question_number = 0
    state.feedback = ""

    return practice_page(state)


# TESTS

# Chemical formula tests

assert_equal(get_atom_counts("H2O"), {"H": 2, "O": 1})
assert_equal(get_atom_counts("CO2"), {"C": 1, "O": 2})
assert_equal(
    get_atom_counts("Ca(OH)2"),
    {"Ca": 1, "O": 2, "H": 2}
)

assert_equal(round(get_molar_mass("H2O"), 2), 18.02)
assert_equal(round(get_molar_mass("CO2"), 2), 44.01)


# Reaction balancing tests

assert_equal(
    balance_reaction("H2 O2", "H2O"),
    "2 H2 + O2 -> 2 H2O"
)

assert_equal(
    balance_reaction("Fe O2", "Fe2O3"),
    "4 Fe + 3 O2 -> 2 Fe2O3"
)

assert_equal(
    balance_reaction("C3H8 O2", "CO2 H2O"),
    "C3H8 + 5 O2 -> 3 CO2 + 4 H2O"
)

assert_equal(
    balance_reaction("Al HCl", "AlCl3 H2"),
    "2 Al + 6 HCl -> 2 AlCl3 + 3 H2"
)

assert_equal(
    balance_reaction("Ca(OH)2 HCl", "CaCl2 H2O"),
    "Ca(OH)2 + 2 HCl -> CaCl2 + 2 H2O"
)


# Limiting reactant tests

assert_equal(
    "Limiting reactant: H2" in calculate_limiting_reactant(
        "H2 O2", "H2O", 2, 32
    ),
    True
)


# Percent yield tests

assert_equal(
    round(calculate_percent_yield(8, 10), 2),
    80.0
)

assert_equal(
    calculate_percent_yield(8, 0),
    -1
)

assert_equal(
    calculate_percent_yield(-2, 10),
    -1
)


# Practice answer tests

assert_equal(normalize_answer(" EXOTHERMIC! "), "exothermic")

assert_equal(
    check_practice_answer("80%", ["80", "80%"]),
    True
)

assert_equal(
    check_practice_answer("wrong", ["correct"]),
    False
)


# Route tests

test_state = State("home", 0, 0, "", make_questions())

assert_equal(type(index(test_state)).__name__, "Page")
assert_equal(type(stoichiometry_page(test_state)).__name__, "Page")
assert_equal(type(limiting_page(test_state)).__name__, "Page")
assert_equal(type(percent_yield_page(test_state)).__name__, "Page")
assert_equal(type(energy_page(test_state)).__name__, "Page")
assert_equal(type(practice_page(test_state)).__name__, "Page")
assert_equal(type(results_page(test_state)).__name__, "Page")

assert_equal(
    type(calculate_reaction(
        test_state, "H2 O2", "H2O"
    )).__name__,
    "Page"
)

assert_equal(
    type(calculate_limiting(
        test_state, "H2 O2", "H2O", 2, 32
    )).__name__,
    "Page"
)

assert_equal(
    type(calculate_yield(test_state, 8, 10)).__name__,
    "Page"
)

test_state = State("home", 0, 0, "", make_questions())

check_answer(test_state, "H2")

assert_equal(test_state.score, 1)
assert_equal(test_state.question_number, 1)

test_state = State("home", 2, 3, "", make_questions())

restart_practice(test_state)

assert_equal(test_state.score, 0)
assert_equal(test_state.question_number, 0)


# START WEBSITE

start_server(State("home", 0, 0, "", make_questions()))

