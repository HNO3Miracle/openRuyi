# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name rand_regex
%global full_version 0.18.1
%global pkgname rand-regex-0.18

Name:           rust-rand-regex-0.18
Version:        0.18.1
Release:        %autorelease
Summary:        Rust crate "rand_regex"
License:        MIT
URL:            https://github.com/kennytm/rand_regex
#!RemoteAsset:  sha256:04db2e382d13679a1e42400e90e306cdbb79dc5cd41bb035ba4eae72e78cdf37
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(rand-0.9) >= 0.9.0
Requires:       crate(regex-syntax-0.8/std) >= 0.8.5

Provides:       crate(%{pkgname}) = %{version}

%description
Source code for takopackized Rust crate "rand_regex"

%package     -n %{name}+unicode
Summary:        Generates random strings and byte strings matching a regex - feature "unicode" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(regex-syntax-0.8/std) >= 0.8.5
Requires:       crate(regex-syntax-0.8/unicode) >= 0.8.5
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/unicode) = %{version}

%description -n %{name}+unicode
This metapackage enables feature "unicode" for the Rust rand_regex crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "default" feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
