import logging
import os

# Конфигурация логирования
os.makedirs("Logs", exist_ok=True)
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s %(message)s',
    handlers=[
        logging.FileHandler('Logs/analytics.log'),
        logging.StreamHandler()
    ]
)

#----------------------------------------------------------------

NUM_OF_STEPS = 3 # koli4estvo randomnih broskov
name = 'data.csv' # nazvanie c4itivaemogo file
name_file_write = 'report'
format_file = 'txt'
#----------------------------------------------------------------

TOKEN = "7866933272:AAHg5AfKirLtoD4Jc5qLV_q-YfYJCk0VM_g"
MY_ID = "952664978"  

#----------------------------------------------------------------


report_config = '''

            Report

            We have made {all_line_number_file_reading_text} observations from tossing a coin: {file_count_0} of them were tails and {file_count_1} of
            them were heads. The probabilities are {file_procent_0:.2f}% and {file_procent_1:.2f}%, respectively. Our
            forecast is that in the next {num_steps} observations we will have: {random_heads} tail and {random_tail} heads.
        '''
        
