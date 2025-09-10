"""
Base Test Class for Dog vs GPT Benchmarks

This module provides the foundation for all cognitive tests.
Each specific test inherits from this base class.

Author: Yobie Benjamin
Date: 2024
"""

import time
import json
import logging
from datetime import datetime
from typing import Dict, List, Any, Optional
from abc import ABC, abstractmethod
import openai
from pathlib import Path


class CognitiveTest(ABC):
    """
    Abstract base class for all cognitive benchmarks.
    
    This class provides common functionality for running tests,
    recording results, and interfacing with the OpenAI API.
    
    Attributes:
        name (str): Name of the cognitive test
        client (OpenAI): OpenAI API client instance
        results (List[Dict]): Collection of test results
        dog_baseline (float): Dog's performance on this test (0.0 to 1.0)
    """
    
    def __init__(self, api_key: str, model: str = "gpt-4", 
                 dog_baseline: float = 1.0, verbose: bool = True):
        """
        Initialize the cognitive test.
        
        Args:
            api_key (str): OpenAI API key
            model (str): Model to test (default: gpt-4)
            dog_baseline (float): Dog's success rate on this test
            verbose (bool): Whether to print detailed output
        """
        self.name = self.__class__.__name__
        self.model = model
        self.dog_baseline = dog_baseline
        self.verbose = verbose
        
        # Initialize OpenAI client
        self.client = openai.OpenAI(api_key=api_key)
        
        # Results storage
        self.results = []
        self.summary = {}
        
        # Setup logging
        self._setup_logging()
        
    def _setup_logging(self):
        """Configure logging for the test."""
        logging.basicConfig(
            level=logging.INFO if self.verbose else logging.WARNING,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        self.logger = logging.getLogger(self.name)
        
    def _make_api_call(self, messages: List[Dict[str, str]], 
                       temperature: float = 0.7,
                       max_tokens: int = 500) -> str:
        """
        Make a call to the OpenAI API.
        
        Args:
            messages: List of message dictionaries
            temperature: Sampling temperature
            max_tokens: Maximum tokens in response
            
        Returns:
            str: The model's response text
            
        Raises:
            Exception: If API call fails after retries
        """
        max_retries = 3
        retry_delay = 1
        
        for attempt in range(max_retries):
            try:
                response = self.client.chat.completions.create(
                    model=self.model,
                    messages=messages,
                    temperature=temperature,
                    max_tokens=max_tokens
                )
                return response.choices[0].message.content
                
            except Exception as e:
                self.logger.warning(f"API call attempt {attempt + 1} failed: {e}")
                if attempt < max_retries - 1:
                    time.sleep(retry_delay * (attempt + 1))
                else:
                    raise
    
    @abstractmethod
    def run_single_test(self) -> Dict[str, Any]:
        """
        Run a single instance of the cognitive test.
        
        This method must be implemented by each specific test.
        
        Returns:
            Dict containing test results including:
                - passed (bool): Whether the test was passed
                - response (str): The model's response
                - details (Dict): Additional test-specific details
        """
        pass
    
    def run_benchmark(self, iterations: int = 20) -> Dict[str, Any]:
        """
        Run the complete benchmark with multiple iterations.
        
        Args:
            iterations (int): Number of test iterations
            
        Returns:
            Dict containing benchmark results and statistics
        """
        self.logger.info(f"Starting {self.name} benchmark with {iterations} iterations")
        
        for i in range(iterations):
            self.logger.info(f"Running iteration {i + 1}/{iterations}")
            
            try:
                result = self.run_single_test()
                result['iteration'] = i + 1
                result['timestamp'] = datetime.now().isoformat()
                self.results.append(result)
                
                if self.verbose:
                    self.logger.info(f"Iteration {i + 1} result: {result['passed']}")
                    
            except Exception as e:
                self.logger.error(f"Error in iteration {i + 1}: {e}")
                self.results.append({
                    'iteration': i + 1,
                    'passed': False,
                    'error': str(e),
                    'timestamp': datetime.now().isoformat()
                })
        
        # Calculate summary statistics
        self._calculate_summary()
        
        return self.get_results()
    
    def _calculate_summary(self):
        """Calculate summary statistics from test results."""
        total_tests = len(self.results)
        passed_tests = sum(1 for r in self.results if r.get('passed', False))
        
        self.summary = {
            'test_name': self.name,
            'model': self.model,
            'total_iterations': total_tests,
            'passed': passed_tests,
            'failed': total_tests - passed_tests,
            'success_rate': passed_tests / total_tests if total_tests > 0 else 0,
            'dog_baseline': self.dog_baseline,
            'dog_wins': self.dog_baseline > (passed_tests / total_tests if total_tests > 0 else 0),
            'timestamp': datetime.now().isoformat()
        }
        
    def get_results(self) -> Dict[str, Any]:
        """
        Get the complete test results.
        
        Returns:
            Dict containing results and summary statistics
        """
        return {
            'summary': self.summary,
            'detailed_results': self.results
        }
    
    def save_results(self, output_dir: str = "results"):
        """
        Save test results to file.
        
        Args:
            output_dir (str): Directory to save results
        """
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)
        
        filename = f"{self.name}_{self.model}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        filepath = output_path / filename
        
        with open(filepath, 'w') as f:
            json.dump(self.get_results(), f, indent=2)
            
        self.logger.info(f"Results saved to {filepath}")
        
    def print_summary(self):
        """Print a human-readable summary of the test results."""
        print("\n" + "="*60)
        print(f"🧪 {self.name} Results")
        print("="*60)
        print(f"Model: {self.model}")
        print(f"Iterations: {self.summary.get('total_iterations', 0)}")
        print(f"Success Rate: {self.summary.get('success_rate', 0):.1%}")
        print(f"Dog Baseline: {self.dog_baseline:.1%}")
        
        if self.summary.get('dog_wins', True):
            print("🐕 Winner: DOG")
        else:
            print("🤖 Winner: AI (Hell has frozen over)")
            
        print("="*60 + "\n")