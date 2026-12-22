# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name linkify
%global full_version 0.11.0
%global pkgname linkify-0.11

Name:           rust-linkify-0.11
Version:        0.11.0
Release:        %autorelease
Summary:        Rust crate "linkify"
License:        MIT OR Apache-2.0
URL:            https://github.com/robinst/linkify
#!RemoteAsset:  sha256:92f9ae2f3d31697697311f016320fe984127e636b45cf5eb5c175b7eb103dadb
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(memchr-2/default) >= 2.0.1

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Takes care to get the boundaries right with surrounding punctuation like parentheses.
Source code for takopackized Rust crate "linkify"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
