# utils package initializer
from .text_processing import clean_text, normalize_text
from .buzzword import detect_buzzwords, BUZZWORDS
from .scraper import extract_text_from_url, fetch_title
from .certification import check_certification, is_valid_cert
