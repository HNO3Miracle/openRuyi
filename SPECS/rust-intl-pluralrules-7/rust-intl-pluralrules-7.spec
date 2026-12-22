# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name intl_pluralrules
%global full_version 7.0.2
%global pkgname intl-pluralrules-7

Name:           rust-intl-pluralrules-7
Version:        7.0.2
Release:        %autorelease
Summary:        Rust crate "intl_pluralrules"
License:        Apache-2.0 OR MIT
URL:            https://github.com/zbraniecki/pluralrules
#!RemoteAsset:  sha256:078ea7b7c29a2b4df841a7f6ac8775ff6074020c6776d48491ce2268e068f972
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(unic-langid-0.9/default) >= 0.9.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "intl_pluralrules"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
