import argparse
import logging
import os
from datetime import datetime
from analytics_worker.config import Config
from analytics_worker.worker import Worker

def main():
    parser = argparse.ArgumentParser(description='Analytics Worker')
    parser.add_argument('--config', help='Path to configuration file')
    parser.add_argument('--log-level', help='Logging level', default='INFO')
    args = parser.parse_args()

    logging.basicConfig(level=getattr(logging, args.log_level.upper()))
    config = Config(args.config)
    worker = Worker(config)
    worker.run()

if __name__ == '__main__':
    start_time = datetime.now()
    try:
        main()
    except Exception as e:
        logging.error(f'Error: {e}')
    finally:
        end_time = datetime.now()
        logging.info(f'Total execution time: {end_time - start_time}')