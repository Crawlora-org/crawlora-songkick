require_relative "lib/crawlora/songkick/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-songkick"
  spec.version = Crawlora::Songkick::VERSION
  spec.summary = "Songkick API client for Crawlora (22 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Songkick API. Access concert discovery, artist tour dates and gigographies, venues, and festivals. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=songkick-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-songkick", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-songkick/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
