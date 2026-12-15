"""A self-building standard library — the toolkit autoforge grows over years.

Each backlog item adds one small, well‑specified, independently tested utility to
a module here and exports it below. Starting from a single seed (``slugify``),
the collection is designed to expand indefinitely: strings, numbers, dates,
collections, encoding, validation, data, structures, algorithms, and more.
"""

from __future__ import annotations

from app.toolkit.algorithms import binary_search, bisect_left, quicksort
from app.toolkit.bits import clear_bit, highest_set_bit, set_bit, toggle_bit
from app.toolkit.calendars import easter_date, last_weekday_of_month, nth_weekday_of_month
from app.toolkit.checkdigit import ean13_check_digit, upc_check_digit
from app.toolkit.cli import confirm_prompt, parse_args_simple, progress_bar
from app.toolkit.collections import chunk, flatten, flatten_deep, group_by, unique
from app.toolkit.colors import hex_to_rgb, rgb_to_hex, rgb_to_hsv
from app.toolkit.combinatorics import multinomial, nth_permutation, permutation_index
from app.toolkit.compression import delta_encode, rle_bytes_decode, rle_bytes_encode
from app.toolkit.config import deep_get, get_env_bool, get_env_int, get_env_list
from app.toolkit.datetimes import humanize_delta, now_utc, parse_iso, to_iso
from app.toolkit.encoding import base58_decode, base58_encode, base62_decode, base62_encode
from app.toolkit.files import human_path, split_extension
from app.toolkit.finance import (
    compound_interest,
    monthly_payment,
    npv,
    present_value,
)
from app.toolkit.functional import compose, curry, pipe
from app.toolkit.geometry import (
    distance_2d,
    haversine,
    manhattan_distance,
    point_in_rect,
    polygon_perimeter,
)
from app.toolkit.graphx import astar, floyd_warshall
from app.toolkit.hashing import crc32, md5_hex, sha1_hex, sha256_hex
from app.toolkit.i18n import format_list, format_ordinal_word, plural_rule_en
from app.toolkit.imageppm import ppm_new, ppm_set_pixel, ppm_to_p3
from app.toolkit.markdown import (
    md_bold,
    md_code,
    md_code_block,
    md_image,
    md_italic,
    md_link,
)
from app.toolkit.mathx import clamp_angle, deg_normalize, factorial_iter, hypot
from app.toolkit.matrix import mat_add, mat_identity, mat_zeros
from app.toolkit.ml import euclidean_knn, linear_fit_gd
from app.toolkit.net import build_query, join_url, remove_query_param, strip_query
from app.toolkit.numbers import clamp, inverse_lerp, lerp, round_to, sign
from app.toolkit.numbertheory import divisor_count, divisor_sum, euler_totient, mobius
from app.toolkit.observability import RateCounter, Stopwatch, Timer
from app.toolkit.parsing import compare_semver, parse_semver
from app.toolkit.physics import kinetic_energy, potential_energy, work_done
from app.toolkit.probability import binomial_pmf, expected_value, poisson_pmf
from app.toolkit.randomness import nanoid, random_hex, random_string, uuid4
from app.toolkit.regexutil import extract_emails, extract_hashtags, extract_mentions, extract_urls
from app.toolkit.resilience import CircuitBreaker, retry
from app.toolkit.scheduling import cron_iter, next_cron_time
from app.toolkit.security import constant_time_equals, generate_token, hash_password
from app.toolkit.serialization import dataclass_to_dict, from_jsonl, to_jsonl
from app.toolkit.statemachine import StateMachine
from app.toolkit.stats import geometric_mean, harmonic_mean, weighted_mean
from app.toolkit.streams import batched, iterate, repeat_each
from app.toolkit.strings import slugify, title_case, truncate, word_wrap
from app.toolkit.structures import LFUCache, LRUCache, TTLCache
from app.toolkit.textsearch import fuzzy_best_match, fuzzy_ratio, highlight, ngrams
from app.toolkit.units import (
    celsius_to_fahrenheit,
    celsius_to_kelvin,
    fahrenheit_to_celsius,
    kg_to_pounds,
    km_to_miles,
    meters_to_feet,
)
from app.toolkit.validation import is_email, is_ipv6, is_url, is_uuid
from app.toolkit.vectors3d import v3_add, v3_dot, v3_sub
from app.toolkit.webframework import Router, path_to_regex

__all__ = [
    "slugify",
    "truncate",
    "word_wrap",
    "title_case",
    "clamp",
    "lerp",
    "inverse_lerp",
    "round_to",
    "sign",
    "euler_totient",
    "mobius",
    "divisor_count",
    "divisor_sum",
    "parse_iso",
    "to_iso",
    "now_utc",
    "humanize_delta",
    "chunk",
    "flatten",
    "flatten_deep",
    "unique",
    "group_by",
    "compose",
    "pipe",
    "curry",
    "base58_encode",
    "base58_decode",
    "base62_encode",
    "base62_decode",
    "md5_hex",
    "sha256_hex",
    "sha1_hex",
    "crc32",
    "is_email",
    "is_url",
    "is_ipv6",
    "is_uuid",
    "parse_semver",
    "compare_semver",
    "LRUCache",
    "LFUCache",
    "TTLCache",
    "binary_search",
    "bisect_left",
    "quicksort",
    "random_string",
    "random_hex",
    "uuid4",
    "nanoid",
    "fuzzy_ratio",
    "fuzzy_best_match",
    "ngrams",
    "highlight",
    "human_path",
    "split_extension",
    "build_query",
    "join_url",
    "strip_query",
    "remove_query_param",
    "hex_to_rgb",
    "rgb_to_hsv",
    "rgb_to_hex",
    "celsius_to_fahrenheit",
    "fahrenheit_to_celsius",
    "celsius_to_kelvin",
    "km_to_miles",
    "meters_to_feet",
    "kg_to_pounds",
    "distance_2d",
    "manhattan_distance",
    "haversine",
    "point_in_rect",
    "polygon_perimeter",
    "compound_interest",
    "monthly_payment",
    "present_value",
    "npv",
    "get_env_bool",
    "get_env_int",
    "get_env_list",
    "deep_get",
    "retry",
    "CircuitBreaker",
    "parse_args_simple",
    "confirm_prompt",
    "progress_bar",
    "Router",
    "path_to_regex",
    "Stopwatch",
    "Timer",
    "RateCounter",
    "to_jsonl",
    "from_jsonl",
    "dataclass_to_dict",
    "constant_time_equals",
    "generate_token",
    "hash_password",
    "set_bit",
    "clear_bit",
    "toggle_bit",
    "highest_set_bit",
    "batched",
    "iterate",
    "repeat_each",
    "hypot",
    "factorial_iter",
    "clamp_angle",
    "deg_normalize",
    "mat_zeros",
    "mat_identity",
    "mat_add",
    "geometric_mean",
    "harmonic_mean",
    "weighted_mean",
    "nth_permutation",
    "permutation_index",
    "multinomial",
    "binomial_pmf",
    "poisson_pmf",
    "expected_value",
    "extract_emails",
    "extract_urls",
    "extract_hashtags",
    "extract_mentions",
    "md_bold",
    "md_italic",
    "md_link",
    "md_image",
    "md_code",
    "md_code_block",
    "easter_date",
    "nth_weekday_of_month",
    "last_weekday_of_month",
    "plural_rule_en",
    "format_list",
    "format_ordinal_word",
    "v3_add",
    "v3_sub",
    "v3_dot",
    "kinetic_energy",
    "potential_energy",
    "work_done",
    "rle_bytes_encode",
    "rle_bytes_decode",
    "delta_encode",
    "ppm_new",
    "ppm_set_pixel",
    "ppm_to_p3",
    "next_cron_time",
    "cron_iter",
    "StateMachine",
    "euclidean_knn",
    "linear_fit_gd",
    "upc_check_digit",
    "ean13_check_digit",
    "floyd_warshall",
    "astar",
]
