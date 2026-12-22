# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name stop-words
%global full_version 0.9.0
%global pkgname stop-words-0.9

Name:           rust-stop-words-0.9
Version:        0.9.0
Release:        %autorelease
Summary:        Rust crate "stop-words"
License:        MIT OR Apache-2.0
URL:            https://github.com/cmccomb/stop-words
#!RemoteAsset:  sha256:645a3d441ccf4bf47f2e4b7681461986681a6eeea9937d4c3bc9febd61d17c71
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(serde-json-1) >= 1.0.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/constructed) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/iso) = %{version}
Provides:       crate(%{pkgname}/nltk) = %{version}
Provides:       crate(%{pkgname}/unimplemented) = %{version}

%description
Source code for takopackized Rust crate "stop-words"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
