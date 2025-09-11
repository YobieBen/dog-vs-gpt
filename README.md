# Dog vs GPT: Cognitive Benchmarks 🐕 vs 🤖

A rigorous, scientific comparison of cognitive capabilities between state-of-the-art LLMs and domestic dogs.

## The Shocking Truth

Your dog is smarter than GPT-5. This repository proves it.

## Quick Results

| Test | Dog Score | GPT-5 Score | Winner |
|------|-----------|-------------|--------|
| Object Permanence | 100% | 0% | 🐕 |
| Causal Reasoning | 100% | 0% | 🐕 |
| One-Shot Learning | 100% | 0% | 🐕 |
| Negation Understanding | 100% | <50% | 🐕 |

## Installation

```bash
git clone https://github.com/yobieben/dog-vs-gpt.git
cd dog-vs-gpt
pip install -r requirements.txt
cp config.yaml.example config.yaml
# Add your OpenAI API key to config.yaml
```

## Quick Start

```bash
# Run all benchmarks
python main.py --all

# Run specific test
python main.py --test object_permanence

# Generate report
python main.py --report
```

## The $1,000 Challenge

I'm offering $1,000 to anyone who can get an LLM to pass these basic cognitive tests that any dog passes naturally. See CHALLENGE.md for details.

## Tests Included

- **Object Permanence**: Can the model understand that objects continue to exist when not observed?
- **Causal Reasoning**: Can the model understand cause and effect relationships?
- **One-Shot Learning**: Can the model learn new rules from single examples?
- **Negation Understanding**: Can the model follow "don't do X" instructions?

## Dog Testing Protocol

See dog_tests/protocols.md for the standardized canine cognitive assessment procedures used as baselines.

## Citation

If you use this benchmark in your research, please cite:

```bibtex
@misc{benjamin2024dogvsgpt,
  title={I Benchmarked GPT-5 Against My Dog. The Dog Won.},
  author={Benjamin, Yobie},
  year={2024},
  url={https://github.com/yobieben/dog-vs-gpt}
}
```

## Author

**Yobie Benjamin** - Researcher in Preprocessing and Graph Optimization

- Twitter: [@yobie](https://x.com/yobie)
- linkedin.com/in/yobie
- Dog: Boba (smarter than your LLM)

## License

MIT License - See [LICENSE](LICENSE) file

## Disclaimer

- No dogs were harmed in the making of these benchmarks.
- Several GPUs were emotionally devastated.
