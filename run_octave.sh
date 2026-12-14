#!/usr/bin/env bash
# Runs main_ppg.m with GNU Octave (headless). One-time setup:
#   brew install octave
#   octave-cli --eval "pkg install -forge control signal"
cd "$(dirname "$0")" || exit 1
octave-cli --no-gui --eval "pkg load signal; set(0,'DefaultFigureVisible','off'); main_ppg"
