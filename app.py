import streamlit as st

def calculate_arithmetic_sequence(first_term, common_difference, num_terms):
    """
    Calculate arithmetic sequence given first term, common difference, and number of terms.
    
    Args:
        first_term (float): The first term of the sequence
        common_difference (float): The common difference between consecutive terms
        num_terms (int): The number of terms to generate
    
    Returns:
        list: A list containing the arithmetic sequence
    """
    sequence = []
    for i in range(num_terms):
        term = first_term + (i * common_difference)
        sequence.append(term)
    return sequence

def calculate_geometric_sequence(first_term, common_ratio, num_terms):
    """
    Calculate geometric sequence given first term, common ratio, and number of terms.
    
    Args:
        first_term (float): The first term of the sequence
        common_ratio (float): The common ratio between consecutive terms
        num_terms (int): The number of terms to generate
    
    Returns:
        list: A list containing the geometric sequence
    """
    sequence = []
    for i in range(num_terms):
        term = first_term * (common_ratio ** i)
        sequence.append(term)
    return sequence

def calculate_geometric_sum(first_term, common_ratio, num_terms):
    """
    Calculate the sum of a geometric sequence.
    
    Args:
        first_term (float): The first term of the sequence
        common_ratio (float): The common ratio between consecutive terms
        num_terms (int): The number of terms to sum
    
    Returns:
        float: The sum of the geometric sequence
    """
    if common_ratio == 1:
        return first_term * num_terms
    else:
        return first_term * (1 - common_ratio ** num_terms) / (1 - common_ratio)

def main():
    # Set page configuration
    st.set_page_config(
        page_title="Sequence Calculator",
        page_icon="🔢",
        layout="centered"
    )
    
    # Main title
    st.title("🔢 Sequence Calculator")
    st.markdown("Calculate and display arithmetic and geometric sequences with custom parameters.")
    
    # Sequence type selection
    st.header("Sequence Type")
    sequence_type = st.radio(
        "Choose sequence type:",
        ["Arithmetic", "Geometric"],
        help="Arithmetic: constant difference between terms. Geometric: constant ratio between terms."
    )
    
    # Create input section
    st.header("Input Parameters")
    
    # Create columns for better layout
    col1, col2, col3 = st.columns(3)
    
    with col1:
        first_term = st.number_input(
            "First Term (a₁)",
            value=1.0,
            step=0.1,
            help=f"The first term of the {sequence_type.lower()} sequence"
        )
    
    with col2:
        if sequence_type == "Arithmetic":
            second_param = st.number_input(
                "Common Difference (d)",
                value=1.0,
                step=0.1,
                help="The constant difference between consecutive terms"
            )
        else:  # Geometric
            second_param = st.number_input(
                "Common Ratio (r)",
                value=2.0,
                step=0.1,
                help="The constant ratio between consecutive terms"
            )
    
    with col3:
        num_terms = st.number_input(
            "Number of Terms (n)",
            min_value=1,
            max_value=1000,
            value=10,
            step=1,
            help="How many terms to display (maximum 1000)"
        )
    
    # Add some spacing
    st.markdown("---")
    
    # Calculate button
    if st.button("Calculate Sequence", type="primary"):
        try:
            # Input validation
            if num_terms <= 0:
                st.error("Number of terms must be a positive integer.")
                return
            
            if num_terms > 1000:
                st.error("Number of terms cannot exceed 1000 for performance reasons.")
                return
            
            # Calculate the sequence
            if sequence_type == "Arithmetic":
                sequence = calculate_arithmetic_sequence(first_term, second_param, num_terms)
                sequence_sum = sum(sequence)
            else:  # Geometric
                sequence = calculate_geometric_sequence(first_term, second_param, num_terms)
                sequence_sum = calculate_geometric_sum(first_term, second_param, num_terms)
            
            # Display results
            st.header("Results")
            
            # Show sequence formula
            st.subheader("Sequence Formula")
            if sequence_type == "Arithmetic":
                if second_param >= 0:
                    st.latex(f"a_n = {first_term} + (n-1) \\times {second_param}")
                else:
                    st.latex(f"a_n = {first_term} + (n-1) \\times ({second_param})")
            else:  # Geometric
                st.latex(f"a_n = {first_term} \\times {second_param}^{{(n-1)}}")
            
            # Display sequence information
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("First Term", f"{first_term}")
            with col2:
                if sequence_type == "Arithmetic":
                    st.metric("Common Difference", f"{second_param}")
                else:
                    st.metric("Common Ratio", f"{second_param}")
            with col3:
                st.metric("Last Term", f"{sequence[-1]}")
            
            # Display the sequence
            st.subheader(f"{sequence_type} Sequence")
            
            # Format the sequence for display
            if len(sequence) <= 20:
                # For shorter sequences, display all terms in a nice format
                sequence_str = ", ".join([str(term) for term in sequence])
                st.write(f"**Sequence:** {sequence_str}")
            else:
                # For longer sequences, show first few, last few, and provide expandable view
                first_few = sequence[:10]
                last_few = sequence[-10:]
                
                first_str = ", ".join([str(term) for term in first_few])
                last_str = ", ".join([str(term) for term in last_few])
                
                st.write(f"**First 10 terms:** {first_str}")
                st.write(f"**Last 10 terms:** {last_str}")
                
                # Expandable section for full sequence
                with st.expander("View Complete Sequence"):
                    # Split into chunks for better readability
                    chunk_size = 10
                    for i in range(0, len(sequence), chunk_size):
                        chunk = sequence[i:i+chunk_size]
                        chunk_str = ", ".join([str(term) for term in chunk])
                        st.write(f"Terms {i+1}-{min(i+chunk_size, len(sequence))}: {chunk_str}")
            
            # Display sum and average
            st.subheader("Additional Information")
            col1, col2 = st.columns(2)
            with col1:
                st.metric("Sum of Sequence", f"{sequence_sum:.6g}")
            with col2:
                if num_terms > 1:
                    average = sequence_sum / num_terms
                    st.metric("Average", f"{average:.6g}")
            
            # Show sum formula
            st.subheader("Sum Formula")
            if sequence_type == "Arithmetic":
                st.latex(f"S_n = \\frac{{n}}{{{2}}} \\times (2a_1 + (n-1)d) = \\frac{{{num_terms}}}{{{2}}} \\times (2 \\times {first_term} + ({num_terms}-1) \\times {second_param}) = {sequence_sum:.6g}")
            else:  # Geometric
                if second_param == 1:
                    st.latex(f"S_n = n \\times a_1 = {num_terms} \\times {first_term} = {sequence_sum:.6g}")
                else:
                    st.latex(f"S_n = a_1 \\times \\frac{{1-r^n}}{{1-r}} = {first_term} \\times \\frac{{1-{second_param}^{{{num_terms}}}}}{{1-{second_param}}} = {sequence_sum:.6g}")
            
        except Exception as e:
            st.error(f"An error occurred while calculating the sequence: {str(e)}")
    
    # Add information section
    st.markdown("---")
    st.header("About Sequences")
    
    with st.expander("Learn More About Arithmetic Sequences"):
        st.markdown("""
        **Arithmetic Sequence:** A sequence where each term after the first is obtained by adding a constant value (common difference) to the previous term.
        
        **General Formula:** aₙ = a₁ + (n-1)d
        - aₙ = nth term
        - a₁ = first term
        - n = term position
        - d = common difference
        
        **Sum Formula:** Sₙ = n/2 × (2a₁ + (n-1)d)
        
        **Examples:**
        - 2, 5, 8, 11, 14... (first term = 2, common difference = 3)
        - 10, 7, 4, 1, -2... (first term = 10, common difference = -3)
        """)
    
    with st.expander("Learn More About Geometric Sequences"):
        st.markdown("""
        **Geometric Sequence:** A sequence where each term after the first is obtained by multiplying the previous term by a constant value (common ratio).
        
        **General Formula:** aₙ = a₁ × r^(n-1)
        - aₙ = nth term
        - a₁ = first term
        - n = term position
        - r = common ratio
        
        **Sum Formula:** 
        - If r ≠ 1: Sₙ = a₁ × (1-r^n)/(1-r)
        - If r = 1: Sₙ = n × a₁
        
        **Examples:**
        - 2, 6, 18, 54, 162... (first term = 2, common ratio = 3)
        - 100, 50, 25, 12.5, 6.25... (first term = 100, common ratio = 0.5)
        """)

if __name__ == "__main__":
    main()
