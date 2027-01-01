# B64ReadBuffer fix and tests contributed by ryurikoneko in
# https://github.com/bubbleboy14/dez/issues/22
import unittest

from dez.buffer import B64ReadBuffer, B64WriteBuffer


class B64ReadBufferTest(unittest.TestCase):
    def test_round_trip_writer_bytes(self):
        reader = B64ReadBuffer()
        reader += B64WriteBuffer(b'hello').get_value()
        self.assertEqual(reader.get_value(), 'hello')

    def test_partial_and_multiple_values(self):
        reader = B64ReadBuffer()
        reader += b'YQ'
        self.assertTrue(reader.empty())
        reader += b'==  Yg==\nY'
        self.assertEqual(reader.get_value(), 'ab')
        reader += b'w==\t'
        self.assertEqual(reader.get_value(), 'abc')

    def test_text_input(self):
        reader = B64ReadBuffer()
        reader += 'YQ== Yg== '
        self.assertEqual(reader.get_value(), 'ab')
