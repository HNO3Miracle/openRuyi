# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name xmlparser
%global full_version 0.13.6
%global pkgname xmlparser-0.13

Name:           rust-xmlparser-0.13
Version:        0.13.6
Release:        %autorelease
Summary:        Rust crate "xmlparser"
License:        MIT OR Apache-2.0
URL:            https://github.com/RazrFalcon/xmlparser
#!RemoteAsset:  sha256:66fee0b777b0f5ac1c69bb06d361268faafa61cd4682ae064a171c16c433e9e4
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/std) = %{version}

%description
Source code for takopackized Rust crate "xmlparser"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
