# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name wildmatch
%global full_version 2.6.1
%global pkgname wildmatch-2

Name:           rust-wildmatch-2
Version:        2.6.1
Release:        %autorelease
Summary:        Rust crate "wildmatch"
License:        MIT
URL:            https://github.com/becheran/wildmatch
#!RemoteAsset:  sha256:29333c3ea1ba8b17211763463ff24ee84e41c78224c16b001cd907e663a38c68
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "wildmatch"

%package     -n %{name}+serde
Summary:        Simple string matching with single- and multi-character wildcard operator - feature "serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(serde-1/derive) >= 1.0.0
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust wildmatch crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
