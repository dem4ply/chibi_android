#!/usr/bin/env python
# -*- coding: utf-8 -*-
import unittest
from chibi_android.command import Adb


class Test_command( unittest.TestCase ):
    def setUp(self):
        pass

    def tearDown(self):
        pass

    def test_should_work(self):
        result = Adb().preview()
        expected = "adb"

        self.assertEqual( result, expected )
