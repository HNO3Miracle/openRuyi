# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name unic-langid
%global full_version 0.9.6
%global pkgname unic-langid-0.9

Name:           rust-unic-langid-0.9
Version:        0.9.6
Release:        %autorelease
Summary:        Rust crate "unic-langid"
License:        MIT OR Apache-2.0
URL:            https://github.com/zbraniecki/unic-locale
#!RemoteAsset:  sha256:a28ba52c9b05311f4f6e62d5d9d46f094bd6e84cb8df7b3ef952748d752a7d05
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(unic-langid-impl-0.9/default) >= 0.9.6

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "unic-langid"

%package     -n %{name}+likelysubtags
Summary:        API for managing Unicode Language Identifiers - feature "likelysubtags"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(unic-langid-impl-0.9/likelysubtags) >= 0.9.6
Provides:       crate(%{pkgname}/likelysubtags) = %{version}

%description -n %{name}+likelysubtags
This metapackage enables feature "likelysubtags" for the Rust unic-langid crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+serde
Summary:        API for managing Unicode Language Identifiers - feature "serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(unic-langid-impl-0.9/serde) >= 0.9.6
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust unic-langid crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+unic-langid-macros
Summary:        API for managing Unicode Language Identifiers - feature "unic-langid-macros" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(unic-langid-macros-0.9/default) >= 0.9.6
Provides:       crate(%{pkgname}/macros) = %{version}
Provides:       crate(%{pkgname}/unic-langid-macros) = %{version}

%description -n %{name}+unic-langid-macros
This metapackage enables feature "unic-langid-macros" for the Rust unic-langid crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "macros" feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
