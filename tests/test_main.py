# -*- coding: utf-8 -*-
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-Element-Commercial
# Please see LICENSE files in the repository root for full details.
from unittest import TestCase
from unittest.mock import patch

from twisted.internet import reactor

from sygnal import sygnal


class MainTestCase(TestCase):
    def test_runs_the_installed_reactor(self) -> None:
        """
        Twisted schedules some of its work, such as flushing small TLS writes, on the
        globally-installed reactor. Sygnal must run that reactor and not another one,
        otherwise outbound requests are never sent.
        """
        # The test runner has already installed a reactor.
        with (
            patch("sygnal.sygnal.asyncioreactor.install"),
            patch("sygnal.sygnal.parse_config", return_value={}),
            patch("sygnal.sygnal.Sygnal") as sygnal_class,
        ):
            sygnal.main()

        _config, used_reactor = sygnal_class.call_args.args
        self.assertIs(used_reactor, reactor)
        sygnal_class.return_value.run.assert_called_once_with()
