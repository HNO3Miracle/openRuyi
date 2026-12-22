# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name display_container
%global full_version 0.9.0
%global pkgname display-container-0.9

Name:           rust-display-container-0.9
Version:        0.9.0
Release:        %autorelease
Summary:        Rust crate "display_container"
License:        MIT OR Apache-2.0
URL:            https://github.com/facebookincubator/gazebo
#!RemoteAsset:  sha256:0a110a75c96bedec8e65823dea00a1d710288b7a369d95fd8a0f5127639466fa
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(either-1/default) >= 1.8.0
Requires:       crate(indenter-0.3/default) >= 0.3.3

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "display_container"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
