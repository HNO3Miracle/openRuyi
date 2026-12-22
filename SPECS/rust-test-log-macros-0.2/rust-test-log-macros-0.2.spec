# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name test-log-macros
%global full_version 0.2.19
%global pkgname test-log-macros-0.2

Name:           rust-test-log-macros-0.2
Version:        0.2.19
Release:        %autorelease
Summary:        Rust crate "test-log-macros"
License:        Apache-2.0 OR MIT
URL:            https://github.com/d-e-s-o/test-log.git
#!RemoteAsset:  sha256:be35209fd0781c5401458ab66e4f98accf63553e8fae7425503e92fdd319783b
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(proc-macro2-1) >= 1.0.32
Requires:       crate(quote-1) >= 1.0.0
Requires:       crate(syn-2/full) >= 2.0.0
Requires:       crate(syn-2/parsing) >= 2.0.0
Requires:       crate(syn-2/printing) >= 2.0.0
Requires:       crate(syn-2/proc-macro) >= 2.0.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/log) = %{version}
Provides:       crate(%{pkgname}/trace) = %{version}
Provides:       crate(%{pkgname}/unstable) = %{version}

%description
Source code for takopackized Rust crate "test-log-macros"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
