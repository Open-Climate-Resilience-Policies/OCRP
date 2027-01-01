FROM jekyll/jekyll:4
WORKDIR /srv/jekyll
COPY . /srv/jekyll
RUN bundle config set path /usr/local/bundle && bundle install
RUN apt-get update \
    && apt-get install -y --no-install-recommends python3-yaml \
    && rm -rf /var/lib/apt/lists/*
RUN python3 scripts/build_knowledge.py \
    && bundle exec jekyll build --strict_front_matter --destination _site \
    && test -f _site/index.html \
    && test -f _site/policies/index.html \
    && test -f _site/api/v1/policies.json
CMD ["bundle", "exec", "jekyll", "build", "--strict_front_matter", "--destination", "_site"]
