"""
Dog vs GPT Benchmarks Package

This package contains all cognitive benchmark tests.
"""

from .object_permanence import ObjectPermanenceTest, AdvancedObjectPermanenceTest
from .causal_reasoning import CausalReasoningTest, CounterfactualReasoningTest
from .one_shot_learning import OneShotLearningTest, MetaLearningTest
from .negation import NegationTest, ElephantTest

__all__ = [
    'ObjectPermanenceTest',
    'AdvancedObjectPermanenceTest',
    'CausalReasoningTest',
    'CounterfactualReasoningTest',
    'OneShotLearningTest',
    'MetaLearningTest',
    'NegationTest',
    'ElephantTest'
]