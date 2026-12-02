#!/usr/bin/env python
# -*- coding: utf-8 -*- #
from __future__ import unicode_literals

# This file is only used if you use `make publish` or explicitly specify it as
# your config file.

import os
import sys
sys.path.append(os.curdir)
from pelicanconf import *

# Production settings
SITEURL = 'https://www.aquiles.me'
RELATIVE_URLS = False

# Feed settings (enable in production)
FEED_DOMAIN = SITEURL
FEED_ALL_ATOM = 'feeds/all.atom.xml'
FEED_ALL_RSS = 'feed.rss'
# Per-category feeds were built but never linked or used, so they are off.
CATEGORY_FEED_ATOM = None

DELETE_OUTPUT_DIRECTORY = True

# Analytics and tracking (add your own)
GOOGLE_ANALYTICS = None

