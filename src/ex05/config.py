NUM_OF_STEPS = 3 # koli4estvo randomnih broskov
name = 'data.csv' # nazvanie c4itivaemogo file
name_file_write = 'Report'
format_file = 'txt'



report_config = '''

            Report

            We have made {all_line_number_file_reading_text} observations from tossing a coin: {file_count_0} of them were tails and {file_count_1} of
            them were heads. The probabilities are {file_procent_0:.2f}\\% and {file_procent_1:.2f}\\%, respectively. Our
            forecast is that in the next {num_steps} observations we will have: {random_heads} tail and {random_tail} heads.
        '''