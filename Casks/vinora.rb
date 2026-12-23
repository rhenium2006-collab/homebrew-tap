cask "vinora" do
  version "1.0.0"
  sha256 "0645b4a7ae686b632c5e97bf81f997ac3bf444f53913344bdf48f860b4b97fc5"

  url "https://github.com/rhenium2006-collab/Vinora/releases/download/v#{version}/Vinora-#{version}-arm64.dmg"
  name "Vinora"
  desc "Music player for local files, cloud libraries, and streaming services"
  homepage "https://github.com/rhenium2006-collab/Vinora"

  depends_on arch: :arm64
  depends_on macos: ">= :monterey"

  app "Vinora.app"

  caveats <<~EOS
    Vinora 1.0.0 requires Xcode Command Line Tools.
    Install them with xcode-select --install if needed.
  EOS
end
