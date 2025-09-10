#!/usr/bin/env python3
"""
Dog vs GPT: Main Benchmark Runner

This script runs the complete cognitive benchmark suite comparing
LLMs to dog intelligence. Spoiler: The dog wins.

Usage:
    python main.py --all              # Run all tests
    python main.py --test negation    # Run specific test
    python main.py --report           # Generate report from existing results
    python main.py --challenge        # Show $10,000 challenge details

Author: Yobie Benjamin
"""

import argparse
import sys
import yaml
import json
from pathlib import Path
from datetime import datetime
from typing import Dict, Any, List
import logging


class DogVsGPTBenchmark:
    """
    Main benchmark runner for Dog vs GPT cognitive tests.
    
    This class orchestrates running all cognitive tests and
    comparing results to dog baseline performance.
    """
    
    def __init__(self, config_path: str = "config.yaml"):
        """
        Initialize the benchmark suite.
        
        Args:
            config_path (str): Path to configuration file
        """
        self.config = self._load_config(config_path)
        self.results = {}
        self.logger = self._setup_logging()
        
    def _load_config(self, config_path: str) -> Dict:
        """Load configuration from YAML file."""
        config_file = Path(config_path)
        
        if not config_file.exists():
            print(f"❌ Config file not found: {config_path}")
            print("📝 Creating from example...")
            
            # Copy example config if it doesn't exist
            example_config = Path("config.yaml.example")
            if example_config.exists():
                config_file.write_text(example_config.read_text())
                print(f"✅ Created {config_path} - Please add your OpenAI API key")
                sys.exit(1)
            else:
                print("❌ config.yaml.example not found!")
                sys.exit(1)
                
        with open(config_file, 'r') as f:
            config = yaml.safe_load(f)
            
        # Validate API key
        if config['openai']['api_key'] == "your-api-key-here":
            print("❌ Please add your OpenAI API key to config.yaml")
            sys.exit(1)
            
        return config
    
    def _setup_logging(self) -> logging.Logger:
        """Set up logging configuration."""
        logging.basicConfig(
            level=logging.INFO if self.config['tests']['verbose'] else logging.WARNING,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        return logging.getLogger("DogVsGPT")
    
    def show_challenge(self):
        """Display the $1,000 challenge details."""
        print("\n" + "="*70)
        print("💰 THE $1,000 CHALLENGE")
        print("="*70)
        print("""
I'm offering $1,000 to anyone who can get an LLM to pass these
basic cognitive tests that any dog passes naturally:

1. ✅ Demonstrate object permanence across sessions
2. ✅ Show genuine causal reasoning with novel scenarios  
3. ✅ Learn a truly new rule from single examples
4. ✅ Consistently understand and apply negation

RULES:
- Use any publicly available LLM
- Tests must use the exact code in this repository
- Results must be reproducible
- Success requires >90% pass rate on all tests
- Dog baseline is 100% on all tests

TO CLAIM:
1. Fork this repository
2. Run the benchmarks with your solution
3. Submit pull request with results
4. Include proof of model/method used

Email: yobie@ieee.org with subject "Dog Challenge Solved"

Good luck! (You'll need it - my dog Boba hasn't been beaten yet)
        """)
        print("="*70)


def main():
    """Main entry point for the benchmark suite."""
    parser = argparse.ArgumentParser(
        description="Dog vs GPT: Proving your dog is smarter than AI"
    )
    
    parser.add_argument(
        '--all',
        action='store_true',
        help='Run all benchmark tests'
    )
    
    parser.add_argument(
        '--test',
        type=str,
        help='Run specific test (e.g., object_permanence, negation)'
    )
    
    parser.add_argument(
        '--report',
        action='store_true',
        help='Generate report from existing results'
    )
    
    parser.add_argument(
        '--challenge',
        action='store_true',
        help='Show $10,000 challenge details'
    )
    
    parser.add_argument(
        '--config',
        type=str,
        default='config.yaml',
        help='Path to configuration file'
    )
    
    args = parser.parse_args()
    
    # Initialize benchmark suite
    benchmark = DogVsGPTBenchmark(config_path=args.config)
    
    # Execute requested action
    if args.challenge:
        benchmark.show_challenge()
    else:
        # No arguments - show help
        parser.print_help()
        print("\n💡 Quick start: python main.py --all")


if __name__ == "__main__":
    main()