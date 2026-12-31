# Open Climate Resilience Policies (OCRP)

A collaborative repository of climate resilience policies, strategies, and best practices for municipalities and organizations worldwide. This site is built with Jekyll and hosted on GitHub Pages.

## 🚀 Quick Start

### For Contributors
1. **Understand the structure**: See [REPOSITORY_ORGANIZATION.md](REPOSITORY_ORGANIZATION.md) for directory guide
2. **Add a policy**: Copy template from `templates/policy-template.md` to `_policies/`
3. **Validate**: Run `python scripts/consistency_guardian.py --all`
4. **Submit**: Create a PR with passing checks

### For Developers
```bash
# Get the code
git clone https://github.com/Open-Climate-Resilience-Policies/OCRP.git
cd OCRP

# Setup
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Optional: settings for the local AI review in the Consistency Guardian
cp example.env .env

# Local development
bundle install
bundle exec jekyll serve --livereload  # http://localhost:4000

# Quality checks
python scripts/consistency_guardian.py --all
python scripts/validate_frontmatter.py
python -m unittest discover -s tests/scripts
```

## 📁 Project Structure

**Content** (What we publish):
- `_policies/` — 32 climate resilience policies (markdown with frontmatter)
- `_layouts/` — Jekyll templates for policy rendering
- `assets/` — CSS, JavaScript, images served to visitors

**Tools** (How we maintain quality):
- `scripts/` — Production tools (consistency checker, validators, link scanner)
- `scripts/tools/` — Experimental tools (not used in standard workflow)
- `templates/` — Policy authoring templates and guides

**Supporting**:
- `archive/` — Deprecated policies and backups
- `evidence/` — Supporting research documents
- `data/` — Auto-generated indices and metadata
- `.github/` — GitHub Actions workflows (site build, accessibility tests, HTML checks, link check)

**Full guide**: See [REPOSITORY_ORGANIZATION.md](REPOSITORY_ORGANIZATION.md)

## ❓ Why is the domain ocrap.net?

The project is **Open Climate Resilience Policies (OCRP)**. The domain `ocrap.net` is a play on *"Oh, crap,"* our reaction to the state of legislative drafting. It is a **nacronym** (*noun*): a lexical construct that masquerades as an acronym but holds no allegiance to specific words.

## 🔍 How policies are checked

Scripts check the links and the metadata of every policy. AI review roles, described on the [Integrity Engine page](https://ocrap.net/integrity-engine/), are prompts that an editor runs by hand. No script checks whether a source supports a claim, so errors can remain. See [About](https://ocrap.net/about/#quality-assurance).

## 🌐 Live Site

The site is available at: https://ocrap.net/

## 📝 Adding New Policies

We welcome contributions! You can add policies in two ways:

1.  **Via GitHub Issues**: Follow the instructions on our [Contribute page](https://ocrap.net/contribute/) to format your policy using AI and submit it as an issue.
2.  **Direct Pull Request**:
    *   Create a new markdown file in `_policies/`.
    *   Add the required frontmatter (title, summary, type, jurisdiction). Add date_enacted only if the text is a law that was adopted.
    *   Submit a Pull Request.

## 📄 License

Content is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
Code is licensed under the AGPL-3.0 License. See LICENSE and <https://www.gnu.org/licenses/agpl-3.0.html>.
