#!/usr/bin/env python
# -*- coding: utf-8 -*-
# 
# Copyright 2015 <+YOU OR YOUR COMPANY+>.
# 
# This is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation; either version 3, or (at your option)
# any later version.
# 
# This software is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
# 
# You should have received a copy of the GNU General Public License
# along with this software; see the file COPYING.  If not, write to
# the Free Software Foundation, Inc., 51 Franklin Street,
# Boston, MA 02110-1301, USA.
# 
from copperhead import *
import numpy
from gnuradio import gr

@cu
def mixing(x,y):
    return map(lambda xi, yi : xi*yi, x, y)

class apxy(gr.sync_block):
    """
    docstring for block apxy
    """
    def __init__(self):
        gr.sync_block.__init__(self,
            name="apxy",
            in_sig=[numpy.float32,numpy.float32],
            out_sig=[numpy.float32])


    def work(self, input_items, output_items):
        # <+signal processing here+>
        with places.gpu0:
             output_items[0][:] = to_numpy(mixing(input_items[0],input_items[1]))
        return len(output_items[0])

