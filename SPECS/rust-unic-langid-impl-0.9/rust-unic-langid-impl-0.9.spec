# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name unic-langid-impl
%global full_version 0.9.6
%global pkgname unic-langid-impl-0.9

Name:           rust-unic-langid-impl-0.9
Version:        0.9.6
Release:        %autorelease
Summary:        Rust crate "unic-langid-impl"
License:        MIT OR Apache-2.0
URL:            https://github.com/zbraniecki/unic-locale
#!RemoteAsset:  sha256:dce1bf08044d4b7a94028c93786f8566047edc11110595914de93362559bc658
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(tinystr-0.8/default) >= 0.8.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/likelysubtags) = %{version}

%description
Source code for takopackized Rust crate "unic-langid-impl"

%package     -n %{name}+binary
Summary:        API for managing Unicode Language Identifiers - feature "binary"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/serde) = %{version}
Requires:       crate(%{pkgname}/serde-json) = %{version}
Provides:       crate(%{pkgname}/binary) = %{version}

%description -n %{name}+binary
This metapackage enables feature "binary" for the Rust unic-langid-impl crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+serde
Summary:        API for managing Unicode Language Identifiers - feature "serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(serde-1/default) >= 1.0.0
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust unic-langid-impl crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+serde-json
Summary:        API for managing Unicode Language Identifiers - feature "serde_json"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(serde-json-1/default) >= 1.0.0
Provides:       crate(%{pkgname}/serde-json) = %{version}

%description -n %{name}+serde-json
This metapackage enables feature "serde_json" for the Rust unic-langid-impl crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
