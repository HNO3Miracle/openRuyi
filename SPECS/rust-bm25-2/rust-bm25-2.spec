# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name bm25
%global full_version 2.3.2
%global pkgname bm25-2

Name:           rust-bm25-2
Version:        2.3.2
Release:        %autorelease
Summary:        Rust crate "bm25"
License:        MIT
URL:            https://github.com/Michael-JB/bm25
#!RemoteAsset:  sha256:1cbd8ffdfb7b4c2ff038726178a780a94f90525ed0ad264c0afaa75dd8c18a64
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(fxhash-0.2/default) >= 0.2.1

Provides:       crate(%{pkgname}) = %{version}

%description
Source code for takopackized Rust crate "bm25"

%package     -n %{name}+default-tokenizer
Summary:        BM25 embedder, scorer, and search engine - feature "default_tokenizer" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(cached-0.56/default) >= 0.56.0
Requires:       crate(deunicode-1/default) >= 1.6.2
Requires:       crate(rust-stemmers-1/default) >= 1.2.0
Requires:       crate(stop-words-0.9/nltk) >= 0.9.0
Requires:       crate(unicode-segmentation-1/default) >= 1.12.0
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/default-tokenizer) = %{version}

%description -n %{name}+default-tokenizer
This metapackage enables feature "default_tokenizer" for the Rust bm25 crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "default" feature.

%package     -n %{name}+language-detection
Summary:        BM25 embedder, scorer, and search engine - feature "language_detection"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/default-tokenizer) = %{version}
Requires:       crate(whichlang-0.1/default) >= 0.1.1
Provides:       crate(%{pkgname}/language-detection) = %{version}

%description -n %{name}+language-detection
This metapackage enables feature "language_detection" for the Rust bm25 crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+parallelism
Summary:        BM25 embedder, scorer, and search engine - feature "parallelism"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(rayon-1/default) >= 1.11.0
Provides:       crate(%{pkgname}/parallelism) = %{version}

%description -n %{name}+parallelism
This metapackage enables feature "parallelism" for the Rust bm25 crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
