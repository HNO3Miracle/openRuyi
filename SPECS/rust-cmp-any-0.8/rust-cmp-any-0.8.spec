# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name cmp_any
%global full_version 0.8.1
%global pkgname cmp-any-0.8

Name:           rust-cmp-any-0.8
Version:        0.8.1
Release:        %autorelease
Summary:        Rust crate "cmp_any"
License:        MIT OR Apache-2.0
URL:            https://github.com/facebookincubator/gazebo
#!RemoteAsset:  sha256:e9b18233253483ce2f65329a24072ec414db782531bdbb7d0bbc4bd2ce6b7e21
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "cmp_any"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
