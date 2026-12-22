# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name serde_html_form
%global full_version 0.3.2
%global pkgname serde-html-form-0.3

Name:           rust-serde-html-form-0.3
Version:        0.3.2
Release:        %autorelease
Summary:        Rust crate "serde_html_form"
License:        MIT
URL:            https://github.com/jplatte/serde_html_form
#!RemoteAsset:  sha256:2acf96b1d9364968fce46ebb548f1c0e1d7eceae27bdff73865d42e6c7369d94
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(form-urlencoded-1/alloc) >= 1.0.1
Requires:       crate(indexmap-2) >= 2.0.0
Requires:       crate(itoa-1/default) >= 1.0.1
Requires:       crate(serde-core-1/alloc) >= 1.0.221

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/std) = %{version}

%description
Source code for takopackized Rust crate "serde_html_form"

%package     -n %{name}+default
Summary:        (De-)serialization support for the `application/x-www-form-urlencoded` format - feature "default"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/ryu) = %{version}
Requires:       crate(%{pkgname}/std) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description -n %{name}+default
This metapackage enables feature "default" for the Rust serde_html_form crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+ryu
Summary:        (De-)serialization support for the `application/x-www-form-urlencoded` format - feature "ryu"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(ryu-1/default) >= 1.0.9
Provides:       crate(%{pkgname}/ryu) = %{version}

%description -n %{name}+ryu
This metapackage enables feature "ryu" for the Rust serde_html_form crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
