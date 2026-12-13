from abc import ABC, abstractmethod


class BaseNormalizer:

    @abstractmethod
    def normalize(self):
        pass