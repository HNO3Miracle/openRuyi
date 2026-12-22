# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name matchit
%global full_version 0.9.1
%global pkgname matchit-0.9

Name:           rust-matchit-0.9
Version:        0.9.1
Release:        %autorelease
Summary:        Rust crate "matchit"
License:        MIT AND BSD-3-Clause
URL:            https://github.com/ibraheemdev/matchit
#!RemoteAsset:  sha256:b3eede3bdf92f3b4f9dc04072a9ce5ab557d5ec9038773bf9ffcd5588b3cc05b
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/test-helpers) = %{version}

%description
Source code for takopackized Rust crate "matchit"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
